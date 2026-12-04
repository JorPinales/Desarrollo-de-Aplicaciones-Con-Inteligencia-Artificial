"""API REST para coordinar los clasificadores de HortiAmiga."""

from dataclasses import asdict
from io import BytesIO
import logging
from secrets import token_hex
from time import perf_counter

from flask import Flask, g, jsonify, request, session
from PIL import Image, UnidentifiedImageError
from werkzeug.exceptions import HTTPException

from agente_hortiamiga import AgenteHortiAmiga, EstadoConversacion


MAX_FOTO = 5 * 1024 * 1024
MAX_PIXELES = 16_000_000
MAX_TEXTO = 1000


class EntradaInvalida(Exception):
    def __init__(self, mensaje, status=400):
        super().__init__(mensaje)
        self.status = status


def leer_foto():
    archivo = request.files.get("imagen")
    if not archivo or not archivo.filename:
        return None
    contenido = archivo.stream.read(MAX_FOTO + 1)
    if len(contenido) > MAX_FOTO:
        raise EntradaInvalida("La foto excede el máximo de 5 MiB.", 413)
    try:
        with Image.open(BytesIO(contenido)) as imagen:
            if imagen.format not in {"JPEG", "PNG"}:
                raise EntradaInvalida("Usa una foto JPG o PNG.", 415)
            if imagen.width * imagen.height > MAX_PIXELES:
                raise EntradaInvalida("La foto excede los 16 megapíxeles.", 413)
            imagen.load()
    except (UnidentifiedImageError, OSError, ValueError, Image.DecompressionBombError) as error:
        raise EntradaInvalida("No se pudo abrir la foto como JPG o PNG legible.", 415) from error
    return contenido


def crear_app(agente: AgenteHortiAmiga, variante_textual: str, *, clave: str | None = None):
    app = Flask(__name__)
    app.config.update(
        SECRET_KEY=clave or token_hex(32),
        MAX_CONTENT_LENGTH=MAX_FOTO + 128 * 1024,
        SESSION_COOKIE_HTTPONLY=True,
        SESSION_COOKIE_SAMESITE="Lax",
    )
    app.logger.setLevel(logging.INFO)

    @app.before_request
    def iniciar_registro():
        g.inicio = perf_counter()
        g.id_solicitud = token_hex(8)

    @app.after_request
    def registrar(respuesta):
        respuesta.headers["X-Request-ID"] = g.id_solicitud
        app.logger.info(
            "id=%s metodo=%s ruta=%s estado=%s ms=%.1f",
            g.id_solicitud, request.method, request.endpoint or "desconocida",
            respuesta.status_code, (perf_counter() - g.inicio) * 1000,
        )
        return respuesta

    @app.errorhandler(EntradaInvalida)
    def error_entrada(error):
        return jsonify(error=str(error), id_solicitud=g.id_solicitud), error.status

    @app.errorhandler(HTTPException)
    def error_http(error):
        mensajes = {
            400: "La solicitud tiene un formato inválido.",
            404: "La ruta solicitada no existe.",
            405: "El método HTTP no está permitido para esta ruta.",
            413: "La solicitud excede el tamaño permitido.",
            415: "Envía JSON o un formulario con una foto JPG o PNG.",
            500: "Ocurrió un error al procesar la consulta.",
        }
        return jsonify(
            error=mensajes.get(error.code, "No se pudo procesar la solicitud."),
            id_solicitud=g.id_solicitud,
        ), error.code

    @app.get("/health")
    def health():
        return jsonify(estado="listo", texto=variante_textual, vision="ResNet50")

    @app.post("/predict")
    def predict():
        foto = leer_foto()
        if foto is None:
            raise EntradaInvalida("Adjunta la foto en el campo imagen.")
        return jsonify(visual=asdict(agente.clasificar_imagen(foto)))

    @app.post("/chat")
    def chat():
        if request.is_json:
            datos = request.get_json()
            if not isinstance(datos, dict):
                raise EntradaInvalida("Envía un objeto JSON con el campo texto.")
            texto = datos.get("texto", "")
            foto = None
        elif request.mimetype == "multipart/form-data":
            texto = request.form.get("texto", "")
            foto = leer_foto()
        else:
            raise EntradaInvalida("Envía JSON o un formulario multipart.", 415)
        if not isinstance(texto, str) or len(texto) > MAX_TEXTO:
            raise EntradaInvalida("El campo texto debe tener hasta 1000 caracteres.")
        if not texto.strip() and foto is None:
            raise EntradaInvalida("Escribe una consulta o adjunta una foto.")

        estado = EstadoConversacion(**session.get("conversacion", {}))
        resultado = agente.procesar(estado, texto=texto, imagen=foto)
        session["conversacion"] = asdict(resultado.estado)
        return jsonify(asdict(resultado))

    @app.post("/chat/reiniciar")
    def reiniciar():
        session.pop("conversacion", None)
        return jsonify(estado="reiniciado")

    return app
