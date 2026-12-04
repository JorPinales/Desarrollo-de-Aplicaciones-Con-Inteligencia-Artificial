"""Interfaz de prueba para la API de HortiAmiga."""

import os

import requests
import streamlit as st


API_URL = os.environ.get("HORTIAMIGA_API_URL", "http://127.0.0.1:5000").rstrip("/")
MAX_FOTO = 5 * 1024 * 1024

st.set_page_config(page_title="HortiAmiga", page_icon="🌱")
st.title("🌱 HortiAmiga")
st.write("Pregunta sobre tu huerto o adjunta una foto de una hoja de jitomate, papa, pimiento morrón o fresa.")
st.caption("La clasificación de imágenes sirve como orientación inicial.")

if "cliente_horti" not in st.session_state:
    st.session_state.cliente_horti = requests.Session()
if "historial_horti" not in st.session_state:
    st.session_state.historial_horti = []

cliente = st.session_state.cliente_horti
historial = st.session_state.historial_horti

with st.sidebar:
    st.subheader("Sesión")
    if st.button("Nueva conversación"):
        cliente.close()
        st.session_state.cliente_horti = requests.Session()
        historial.clear()
        st.rerun()
    st.caption("Adjunta un JPG o PNG de hasta 5 MiB. Procura que solo aparezca la hoja.")

for rol, mensaje in historial:
    with st.chat_message(rol):
        if rol == "user":
            st.text(mensaje)
        else:
            st.write(mensaje)

entrada = st.chat_input(
    "Escribe tu consulta o adjunta una foto",
    max_chars=1000,
    accept_file=True,
    file_type=["jpg", "jpeg", "png"],
    max_upload_size=5,
)
if entrada:
    texto = entrada.text.strip()
    foto = entrada.files[0] if entrada.files else None
    if not texto and foto is None:
        st.warning("Escribe una consulta o adjunta una foto.")
        st.stop()
    if foto is not None and foto.size > MAX_FOTO:
        st.warning("La foto excede el máximo de 5 MiB.")
        st.stop()

    try:
        with st.spinner("HortiAmiga está revisando tu consulta…"):
            if foto is None:
                respuesta = cliente.post(f"{API_URL}/chat", json={"texto": texto}, timeout=(4, 60))
            else:
                respuesta = cliente.post(
                    f"{API_URL}/chat",
                    data={"texto": texto},
                    files={"imagen": (foto.name, foto.getvalue(), foto.type)},
                    timeout=(4, 60),
                )
            datos = respuesta.json()
    except requests.RequestException:
        st.error("La API no respondió. Revisa que Flask siga activo y vuelve a intentarlo.")
        st.stop()

    if not respuesta.ok:
        st.error(datos.get("error", "No se pudo procesar la consulta."))
        st.stop()

    mensaje_usuario = "\n".join(parte for parte in (texto, "📎 Foto adjunta" if foto else "") if parte)
    historial.extend((("user", mensaje_usuario), ("assistant", datos["mensaje"])))
    st.rerun()
