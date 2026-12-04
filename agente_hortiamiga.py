"""Coordina la inferencia y el seguimiento de una consulta de HortiAmiga."""

from dataclasses import dataclass
import re
import unicodedata
from typing import Callable

from catalogo_visual import CLASES


@dataclass(frozen=True)
class PrediccionVisual:
    clase: str
    puntaje: float


@dataclass(frozen=True)
class EstadoConversacion:
    esperando_foto: bool = False
    seguimiento_pendiente: bool = False
    clase_visual: str | None = None
    esperando_evolucion: bool = False
    espacio_siembra: str | None = None
    opciones_siembra: tuple[str, ...] = ()
    cultivo_elegido: str | None = None
    esperando_humedad: bool = False
    ofreciendo_riego: bool = False


@dataclass(frozen=True)
class RespuestaAgente:
    mensaje: str
    estado: EstadoConversacion
    intencion: str | None = None
    visual: PrediccionVisual | None = None


AFIRMACIONES = {"si", "si por favor", "claro", "dale", "de acuerdo", "por favor"}
NEGACIONES = {"no", "no gracias", "ahora no", "por ahora no", "otro dia"}
ORIENTACION = (
    "Toma otra foto de la misma hoja con buena luz y registra si las manchas "
    "cambian o aparecen en otras hojas."
)
AVANCE = re.compile(
    r"\b(?:nuevas manchas|mas manchas|manchas nuevas|se (?:extendi\w*|propag\w*|esparci\w*)"
    r"|empeor\w*|en (?:mas|otras) h?ojas)\b"
)
ESTABLE = re.compile(
    r"\b(?:sigue igual|siguen igual|sin cambios|no (?:se ha[n]? |se )?"
    r"(?:ha[n]? )?(?:avanz\w*|aparec\w*|extendi\w*|empeor\w*)|no hay (?:nuevas manchas|mas manchas))\b"
)
SOLO_ESAS_HOJAS = re.compile(
    r"(?:no )?(?:por ahora )?(?:solo|solamente|unicamente|nada mas|nomas) "
    r"(?:en )?(?:esa|esas|esta|estas|la misma|las mismas) h?ojas?"
)


def orientar_seguimiento(clase):
    ficha = CLASES.get(clase)
    if ficha is None:
        return ORIENTACION
    recomendacion = ficha.consejo
    if ficha.condicion == "hoja saludable":
        return recomendacion + " Si ya observaste manchas, dime si aparecieron en otras hojas."
    partes = [recomendacion]
    fuente = ""
    if ficha.condicion == "tizón temprano":
        partes.append("Revisa primero las hojas viejas cercanas al suelo. Observa si las manchas mayores tienen anillos concéntricos.")
        fuente = "early-blight-in-tomato-and-potato"
    elif ficha.condicion == "mancha bacteriana":
        partes.append("En el pimiento, observa si hay puntos cafés pequeños y redondos." if ficha.cultivo == "pimiento morrón"
                      else "En el jitomate, observa si las manchas pequeñas tienen un borde amarillo.")
        fuente = "bacterial-spot-of-tomato-and-pepper"
    partes.extend([ORIENTACION, "¿Han aparecido manchas en otras hojas?"])
    if fuente:
        partes.append("\n\n[Guía visual · Universidad de Minnesota](https://extension.umn.edu/agriculture/specialty-crops/vegetable-farming/disease-management/" + fuente + ")")
    return " ".join(parte for parte in partes if parte)


def normalizar_respuesta(texto: str) -> str:
    texto = unicodedata.normalize("NFKD", texto.casefold())
    texto = "".join(letra for letra in texto if not unicodedata.combining(letra))
    return " ".join(re.findall(r"[a-z]+|[0-9]+", texto))


NUMEROS = "cero una dos tres cuatro cinco seis siete ocho nueve diez once doce".split()
HORAS = re.compile(r"\b(\d{1,2}|" + "|".join(NUMEROS) + r")\s*(?:horas?|hrs?|h)\b")
SIEMBRA = re.compile(r"\b(?:sembrar|siembro|plantar|planto|cultivar|cultivo en)\b")

GUIA_MACETAS = "[Guía de huertos en macetas · Universidad de Maryland](https://extension.umd.edu/resource/growing-vegetables-containers-and-salad-tables)"
GUIA_RIEGO = "[Guía de riego · Universidad de Minnesota](https://extension.umn.edu/garden-and-home/yard-and-garden/gardening-in-minnesota/fertilizing-and-watering-container-plants)"
CULTIVO = re.compile(r"\b(pimiento(?: morron)?|jitomate|tomate|lechuga|rabano|albahaca|cilantro|chile|menta|zanahoria|cebolla|papa|fresa)\b")
VOLUMEN = {
    "jitomate": "Para jitomate estándar, calcula al menos 19 litros por planta. Para cherry, la referencia mínima es de unos 7.6 litros.",
    "pimiento": "Para un pimiento, calcula al menos 19 litros por planta.",
    "lechuga": "Para lechuga de hoja, toma unos 2 litros como referencia mínima por planta.",
    "rábano": "Para un rábano, la referencia mínima es de aproximadamente medio litro; deja espacio entre raíces si siembras varios.",
}


def orientar_riego(cultivo, espacio):
    sujeto = f" tu planta de {cultivo}" if cultivo else ""
    mensaje = (f"Para decidir si regar{sujeto}, toca la tierra justo bajo la superficie. "
               "Con calor o viento conviene revisarla más seguido. "
               "¿La sientes seca o todavía húmeda?")
    return RespuestaAgente(mensaje + "\n\n" + GUIA_RIEGO,
                           EstadoConversacion(cultivo_elegido=cultivo, espacio_siembra=espacio, esperando_humedad=True),
                           "consultar_riego")


def recomendar_en_maceta(espacio, horas):
    # Rangos de iluminación de los cultivos de maceta en la base del Avance 1.
    opciones = []
    if 4 <= horas <= 6:
        opciones.extend(("lechuga", "rábano", "cilantro"))
    if 5 <= horas <= 7:
        opciones.append("albahaca")
    if opciones:
        lista = ", ".join(opciones[:-1]) + " o " + opciones[-1] if len(opciones) > 1 else opciones[0]
        mensaje = f"Con {horas} horas de sol en tu {espacio}, puedes sembrar {lista}. ¿Cuál te gustaría cultivar?"
    elif horas < 4:
        mensaje = f"Con {horas} horas de sol, tu {espacio} recibe poca luz para las opciones que tengo registradas. Si la cambias de lugar, dime cuántas horas recibe allí."
    else:
        mensaje = f"Con {horas} horas de sol, revisa si tu {espacio} recibe sombra por la tarde. Si puedes darle sol suave durante 5 a 7 horas, podrías probar con albahaca."
        opciones.append("albahaca")
    return RespuestaAgente(mensaje, EstadoConversacion(espacio_siembra=espacio, opciones_siembra=tuple(opciones)), "recomendar_hortaliza")


class AgenteHortiAmiga:
    """Usa servicios de inferencia inyectados y devuelve estado por sesión."""

    def __init__(
        self,
        clasificar_texto: Callable[[str], str],
        responder_texto: Callable[[str, str], str],
        clasificar_imagen: Callable[[bytes], PrediccionVisual],
    ):
        self.clasificar_texto = clasificar_texto
        self.responder_texto = responder_texto
        self.clasificar_imagen = clasificar_imagen

    def procesar(
        self,
        estado: EstadoConversacion,
        texto: str = "",
        imagen: bytes | None = None,
    ) -> RespuestaAgente:
        texto = texto.strip()
        if not texto and imagen is None:
            return RespuestaAgente("Escribe una consulta o adjunta una foto.", estado)

        accion = normalizar_respuesta(texto)
        if imagen is None and (estado.seguimiento_pendiente or estado.esperando_evolucion):
            if estado.esperando_evolucion and accion in {"no gracias", "ahora no", "por ahora no", "otro dia"}:
                return RespuestaAgente("De acuerdo. Podemos retomar la revisión más adelante.", EstadoConversacion())
            if estado.esperando_evolucion and SOLO_ESAS_HOJAS.fullmatch(accion):
                ficha = CLASES.get(estado.clase_visual)
                cultivo = f" de {ficha.cultivo}" if ficha else ""
                return RespuestaAgente(
                    f"Entendido, por ahora solo ves manchas en esas hojas{cultivo}. "
                    "Guarda una foto de referencia y revisa las hojas cercanas durante los próximos días. "
                    "Si aparecen manchas en otras hojas, cuéntamelo.",
                    estado,
                )
            if ESTABLE.search(accion) or (estado.esperando_evolucion and accion == "no"):
                return RespuestaAgente(
                    "Si las manchas siguen igual, conserva una foto de referencia y revisa "
                    "las hojas cercanas durante los próximos días. Puedes contarme si notas cambios.",
                    EstadoConversacion(clase_visual=estado.clase_visual, esperando_evolucion=True),
                )
            if AVANCE.search(accion) or (estado.esperando_evolucion and accion in AFIRMACIONES):
                return RespuestaAgente(
                    "Si ya ves manchas en otras hojas, riega al pie y evita manipular la planta "
                    "mientras el follaje esté húmedo. Fotografía la planta completa y una hoja recién "
                    "afectada para consultar a un servicio de orientación fitosanitaria. "
                    "Si también ves manchas en los tallos o frutos, anótalo para la consulta.",
                    EstadoConversacion(clase_visual=estado.clase_visual),
                )
        if imagen is None and estado.seguimiento_pendiente:
            if accion in AFIRMACIONES:
                return RespuestaAgente(
                    orientar_seguimiento(estado.clase_visual),
                    EstadoConversacion(clase_visual=estado.clase_visual, esperando_evolucion=True),
                )
            if accion in NEGACIONES:
                return RespuestaAgente(
                    "De acuerdo. Puedes hacerme otra consulta cuando quieras.",
                    EstadoConversacion(),
                )
        if imagen is None and estado.esperando_foto and accion in AFIRMACIONES:
            return RespuestaAgente("Adjunta una foto clara de una hoja de jitomate, papa, pimiento morrón o fresa.", estado)
        if imagen is None and estado.esperando_foto and accion in NEGACIONES:
            return RespuestaAgente(
                "Podemos seguir por texto. Cuéntame qué cambios has observado en la planta.",
                EstadoConversacion(),
            )

        intencion = self.clasificar_texto(texto) if texto else None
        if imagen is None:
            mencion = CULTIVO.search(accion)
            cultivo = estado.cultivo_elegido
            if mencion:
                nombre = mencion.group()
                cultivo = {"tomate": "jitomate", "pimiento morron": "pimiento", "chile": "pimiento", "rabano": "rábano"}.get(nombre, nombre)
            if estado.esperando_humedad and re.fullmatch(
                r"(?:(?:la tierra|el sustrato|esta|sigue|se siente|la siento|todavia|muy|un poco) )*(?:humed[oa]|mojad[oa]|sec[oa]|empapad[oa])", accion
            ):
                seca = accion.endswith(("seca", "seco"))
                consejo = ("Riega despacio al pie de la planta. En maceta, humedece toda la mezcla hasta que salga agua por los orificios y vacía el plato."
                           if seca else "Espera para volver a regar y revisa la humedad mañana. Si hay agua acumulada en el plato de la maceta, vacíalo.")
                return RespuestaAgente(consejo + "\n\n" + GUIA_RIEGO, EstadoConversacion(cultivo_elegido=cultivo), "consultar_riego")
            if cultivo in VOLUMEN and "maceta" in accion and re.search(r"\b(?:tamano|litros|capacidad|volumen|grande|cabe)\b", accion):
                return RespuestaAgente(VOLUMEN[cultivo] + " Elige una maceta con drenaje.\n\n" + GUIA_MACETAS,
                                       EstadoConversacion(cultivo_elegido=cultivo), "recomendar_hortaliza")
            if cultivo in {"jitomate", "pimiento"} and intencion == "consultar_iluminacion" and not SIEMBRA.search(accion):
                return RespuestaAgente(f"Para {cultivo}, busca un lugar con 6 a 8 horas de sol directo al día. Cuenta las horas en que el sol llega a las hojas.\n\n" + GUIA_MACETAS,
                                       EstadoConversacion(cultivo_elegido=cultivo), intencion)
            maceta = re.search(r"\bmaceta(?: pequena| chica)?\b", accion)
            consulta_siembra = maceta and (SIEMBRA.search(accion) or intencion == "recomendar_hortaliza")
            espacio = maceta.group().replace("pequena", "pequeña") if consulta_siembra else estado.espacio_siembra
            horas = HORAS.search(accion)
            replica = re.fullmatch(r"(?:(?:recibe|unas|aproximadamente|como|son) )*(?:\d+|\w+)(?: (?:h|hrs?|horas?))?(?: (?:de (?:luz|sol)|al dia|directas))*", accion)
            if espacio and (consulta_siembra or replica):
                valor = horas.group(1) if horas else accion
                if valor in NUMEROS or valor.isdigit():
                    cantidad = NUMEROS.index(valor) if valor in NUMEROS else int(valor)
                    if cantidad <= 24:
                        return recomendar_en_maceta(espacio, cantidad)
                if consulta_siembra:
                    return RespuestaAgente(
                        f"Para elegir qué sembrar en tu {espacio}, ¿cuántas horas de sol directo recibe al día?",
                        EstadoConversacion(espacio_siembra=espacio), "recomendar_hortaliza",
                    )
            for opcion in estado.opciones_siembra:
                if accion in {normalizar_respuesta(prefijo + opcion) for prefijo in ("", "la ", "el ", "prefiero ", "me gusta ", "quiero ")}:
                    return RespuestaAgente(
                        self.responder_texto(opcion, "consultar_sustrato") + " ¿Quieres saber cómo regarla?",
                        EstadoConversacion(cultivo_elegido=opcion, ofreciendo_riego=True), "consultar_sustrato",
                    )
            if estado.cultivo_elegido and ((estado.ofreciendo_riego and accion in AFIRMACIONES) or re.fullmatch(
                r"(?:y )?(?:como|cuando|cada cuanto) (?:la |lo |se )?(?:riego|riega|regarla|regarlo)", accion
            )):
                return orientar_riego(cultivo, estado.espacio_siembra)
            if intencion == "consultar_riego":
                return orientar_riego(cultivo, estado.espacio_siembra)
        if imagen is not None:
            visual = self.clasificar_imagen(imagen)
            ficha = CLASES[visual.clase]
            partes = []
            if intencion not in (None, "consultar_problema", "fallback"):
                partes.append(self.responder_texto(texto, intencion))
            partes.append(
                f"La imagen se parece más a {ficha.cultivo} con {ficha.condicion} "
                f"(puntaje del modelo: {visual.puntaje:.1%}). "
                "Esta clasificación es orientativa."
            )
            partes.append(
                f"**Recomendación inicial.** {orientar_seguimiento(visual.clase)}"
            )
            return RespuestaAgente(
                "\n\n".join(partes),
                EstadoConversacion(clase_visual=visual.clase, esperando_evolucion=True),
                intencion, visual,
            )

        respuesta = self.responder_texto(texto, intencion)
        esperando_foto = intencion == "consultar_problema"
        if esperando_foto:
            respuesta += " Si cultivas jitomate, papa, pimiento morrón o fresa, puedes adjuntar una foto clara de la hoja."
        return RespuestaAgente(
            respuesta, EstadoConversacion(esperando_foto=esperando_foto), intencion,
        )
