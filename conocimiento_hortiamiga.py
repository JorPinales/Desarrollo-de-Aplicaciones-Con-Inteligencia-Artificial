"""Base de conocimiento y respuestas del Avance 1 adaptadas a la SVM."""


import re
import unicodedata


def normalizar_texto(texto):
    """Convierte el texto a una forma uniforme para compararlo."""
    texto = str(texto).lower()
    texto = unicodedata.normalize("NFKD", texto)
    texto = texto.encode("ascii", "ignore").decode("utf-8")
    texto = re.sub(r"[^a-z0-9\s]", " ", texto)
    return re.sub(r"\s+", " ", texto).strip()


base_conocimiento = {
    "jitomate": {
        "temporada": "primavera y comienzos de verano, evitando frío intenso",
        "riego": "riego regular de 2 a 4 veces por semana; revisa que el sustrato esté ligeramente húmedo y sin encharcamientos",
        "luz": "entre 6 y 8 horas de sol directo",
        "sustrato": "suelto, fértil, con composta y buen drenaje"
    },
    "chile": {
        "temporada": "primavera, cuando disminuye el riesgo de temperaturas bajas",
        "riego": "riego moderado de 2 a 3 veces por semana, ajustado al calor y al tamaño de la maceta",
        "luz": "al menos 6 horas de sol directo",
        "sustrato": "fértil, aireado y con drenaje eficiente"
    },
    "lechuga": {
        "temporada": "otoño, invierno o primavera en climas templados",
        "riego": "riego ligero y frecuente para mantener humedad uniforme, sin saturar la tierra",
        "luz": "de 4 a 6 horas de luz; agradece semisombra cuando hace mucho calor",
        "sustrato": "rico en materia orgánica y capaz de conservar humedad sin encharcarse"
    },
    "zanahoria": {
        "temporada": "otoño a primavera en climas templados",
        "riego": "riego ligero y constante para evitar que el suelo se seque por completo",
        "luz": "entre 4 y 6 horas de sol",
        "sustrato": "profundo, suelto y sin piedras para permitir el crecimiento de la raíz"
    },
    "rabano": {
        "temporada": "otoño, invierno o primavera; evita periodos de calor extremo",
        "riego": "riego ligero y regular para mantener la humedad",
        "luz": "de 4 a 6 horas de sol",
        "sustrato": "suelto, ligero y con buen drenaje"
    },
    "cebolla": {
        "temporada": "otoño o invierno en zonas templadas, según la variedad",
        "riego": "riego moderado; reduce la frecuencia cuando el bulbo se acerque a la madurez",
        "luz": "al menos 6 horas de sol directo",
        "sustrato": "suelto, fértil y bien drenado"
    },
    "cilantro": {
        "temporada": "otoño a primavera; el calor intenso acelera su floración",
        "riego": "riego ligero de 2 a 3 veces por semana, según la temperatura",
        "luz": "entre 4 y 6 horas de luz, con semisombra en clima caluroso",
        "sustrato": "ligero, con materia orgánica y buen drenaje"
    },
    "albahaca": {
        "temporada": "primavera y verano",
        "riego": "riego regular cuando la superficie del sustrato empiece a secarse",
        "luz": "entre 5 y 7 horas de luz o sol suave",
        "sustrato": "fértil, aireado y con buen drenaje"
    },
    "menta": {
        "temporada": "primavera y otoño, aunque puede mantenerse gran parte del año en clima templado",
        "riego": "riego frecuente para conservar el sustrato ligeramente húmedo",
        "luz": "luz abundante o semisombra; evita el sol fuerte de la tarde",
        "sustrato": "rico en materia orgánica y con buena retención de humedad"
    }
}


recomendaciones_espacio = {
    "balcon": ["lechuga", "rabano", "cilantro", "albahaca"],
    "ventana": ["cilantro", "albahaca", "menta"],
    "patio": ["jitomate", "chile", "lechuga", "zanahoria"],
    "azotea": ["jitomate", "chile", "cebolla", "rabano"],
    "maceta": ["lechuga", "rabano", "cilantro", "albahaca"]
}


problemas_frecuentes = {
    "hojas amarillas": "pueden relacionarse con exceso de riego, drenaje deficiente o falta de nutrientes. Revisa la humedad antes de volver a regar",
    "manchas": "pueden aparecer por hongos, quemadura solar o daño de plagas. Evita mojar las hojas por la noche y observa si las manchas se extienden",
    "marchitez": "revisa primero la humedad del sustrato y la exposición al calor. Tanto la falta como el exceso de agua pueden causar marchitez",
    "crecimiento lento": "revisa horas de luz, tamaño de la maceta, drenaje y disponibilidad de nutrientes",
    "pulgon": "retira los insectos con agua a presión suave y revisa el envés de las hojas. Aísla la planta si la presencia aumenta",
    "mosca blanca": "revisa el envés de las hojas, retira las más afectadas y utiliza trampas adhesivas amarillas como medida de monitoreo",
    "cochinilla": "retira manualmente los individuos visibles y separa temporalmente la planta de las demás"
}


intenciones = {
    "saludo": {
        "ejemplos": ["hola", "buenos dias", "buenas tardes", "que tal hortiamiga", "necesito orientacion"],
        "claves": ["hola", "buenos dias", "buenas tardes", "buenas noches", "saludos"],
        "respuesta": "¡Hola! Soy HortiAmiga. Puedo orientarte para iniciar un huerto y resolver dudas sobre hortalizas, temporada, riego, luz, sustrato y problemas frecuentes."
    },
    "iniciar_huerto": {
        "ejemplos": ["quiero iniciar un huerto", "como empiezo mi huerto", "que necesito para comenzar", "primeros pasos para cultivar", "quiero hacer un huerto en casa"],
        "claves": ["iniciar huerto", "empezar huerto", "comenzar huerto", "primeros pasos", "hacer huerto"],
        "respuesta": "Para comenzar, identifica el espacio disponible, calcula sus horas de luz, elige recipientes con drenaje y empieza con pocos cultivos. Después podemos elegir hortalizas adecuadas para tu espacio."
    },
    "recomendar_hortaliza": {
        "ejemplos": ["que puedo sembrar en mi balcon", "recomiendame una hortaliza", "que cultivo cabe en una maceta", "que plantar en poco espacio", "cultivos para una azotea"],
        "claves": ["que sembrar", "que plantar", "que cultivar", "recomienda", "recomiendame", "cultivos para", "hortalizas para"],
        "respuesta": "Puedo recomendarte cultivos si me indicas si utilizarás balcón, ventana, patio, azotea o maceta. También ayuda conocer las horas de luz."
    },
    "consultar_temporada": {
        "ejemplos": ["cuando se siembra el jitomate", "en que temporada planto rabano", "fecha para cultivar lechuga", "puedo sembrar en invierno", "mejor epoca para el cilantro"],
        "claves": ["temporada", "epoca", "cuando sembrar", "cuando plantar", "fecha de siembra", "primavera", "verano", "otono", "invierno"],
        "respuesta": "Indícame el cultivo y te compartiré una temporada general. La fecha exacta puede variar según el clima de tu localidad."
    },
    "consultar_riego": {
        "ejemplos": ["cada cuanto riego el jitomate", "cuanta agua necesita la lechuga", "frecuencia de riego", "debo regar diario", "como regar mi albahaca"],
        "claves": ["riego", "regar", "agua", "humedad", "cada cuanto"],
        "respuesta": "Dime qué cultivo tienes para darte una orientación de riego. Comprueba siempre la humedad del sustrato porque el clima y la maceta modifican la frecuencia."
    },
    "consultar_iluminacion": {
        "ejemplos": ["cuanto sol necesita el chile", "horas de luz para cilantro", "puede estar en sombra", "necesita sol directo", "sirve la semisombra"],
        "claves": ["luz", "sol", "sombra", "semisombra", "iluminacion", "horas de sol"],
        "respuesta": "Indícame el cultivo para orientarte sobre sus necesidades de luz. Observa también el sol real que recibe tu espacio durante el día."
    },
    "consultar_sustrato": {
        "ejemplos": ["que tierra necesita la zanahoria", "sustrato para jitomate", "que mezcla uso en la maceta", "necesita composta", "como preparar la tierra"],
        "claves": ["sustrato", "tierra", "composta", "abono", "mezcla", "drenaje"],
        "respuesta": "Dime qué deseas cultivar. En general, las macetas necesitan un sustrato aireado, materia orgánica y orificios que permitan drenar el exceso de agua."
    },
    "consultar_problema": {
        "ejemplos": ["mi planta tiene hojas amarillas", "aparecieron manchas en las hojas", "mi lechuga esta marchita", "hay pulgones en el chile", "la planta crece muy lento"],
        "claves": ["hojas amarillas", "manchas", "marchita", "marchitez", "pulgon", "mosca blanca", "cochinilla", "plaga", "crecimiento lento", "no crece"],
        "respuesta": "Describe el síntoma visible y, si es posible, indica el cultivo. Te daré una orientación preventiva, no un diagnóstico definitivo."
    },
    "despedida": {
        "ejemplos": ["gracias", "hasta luego", "adios", "eso es todo", "nos vemos"],
        "claves": ["gracias", "hasta luego", "adios", "nos vemos", "eso es todo"],
        "respuesta": "¡Con gusto! Espero que tu huerto siga creciendo. Hasta pronto."
    }
}


catalogo_entidades = {
    "cultivo": {
        "jitomate": ["jitomate", "tomate"],
        "chile": ["chile", "chiles"],
        "lechuga": ["lechuga", "lechugas"],
        "zanahoria": ["zanahoria", "zanahorias"],
        "rabano": ["rabano", "rabanos"],
        "cebolla": ["cebolla", "cebollas"],
        "cilantro": ["cilantro"],
        "albahaca": ["albahaca"],
        "menta": ["menta", "hierbabuena"]
    },
    "espacio": {
        "balcon": ["balcon"],
        "ventana": ["ventana", "repisa"],
        "patio": ["patio"],
        "azotea": ["azotea", "terraza"],
        "maceta": ["maceta", "macetas", "jardinera"]
    },
    "iluminacion": {
        "sol directo": ["sol directo", "mucho sol"],
        "semisombra": ["semisombra", "media sombra", "poco sol"],
        "sombra": ["sombra", "sin sol"]
    },
    "problema": {
        "hojas amarillas": ["hojas amarillas", "hoja amarilla", "amarillentas"],
        "manchas": ["manchas", "mancha en las hojas"],
        "marchitez": ["marchita", "marchito", "marchitez", "decaida"],
        "crecimiento lento": ["crecimiento lento", "no crece", "crece poco"],
        "pulgon": ["pulgon", "pulgones"],
        "mosca blanca": ["mosca blanca"],
        "cochinilla": ["cochinilla", "cochinillas"]
    }
}


def detectar_entidades(mensaje):
    texto = normalizar_texto(mensaje)
    entidades = {}

    for tipo, valores in catalogo_entidades.items():
        for valor, alias in valores.items():
            if any(re.search(rf"\b{re.escape(normalizar_texto(a))}\b", texto) for a in alias):
                entidades[tipo] = valor
                break

    return entidades


def responder_texto(mensaje, intencion):
    entidades = detectar_entidades(mensaje)
    cultivo = entidades.get("cultivo")
    espacio = entidades.get("espacio")
    problema = entidades.get("problema")

    if intencion == "fallback":
        respuesta = (
            "No estoy segura de haber entendido. Puedes preguntarme cómo iniciar un huerto, "
            "qué hortaliza cultivar o sobre temporada, riego, luz, sustrato y problemas frecuentes."
        )
    elif intencion == "recomendar_hortaliza" and espacio:
        opciones = recomendaciones_espacio.get(espacio, [])
        respuesta = (
            f"Para un espacio tipo {espacio} puedes considerar: {', '.join(opciones)}. "
            "Antes de elegir, confirma cuántas horas de luz recibe el lugar."
        )
    elif intencion == "recomendar_hortaliza" and cultivo:
        respuesta = (
            f"{cultivo.capitalize()} puede cultivarse en un huerto urbano. "
            f"Necesita {base_conocimiento[cultivo]['luz']} y un sustrato {base_conocimiento[cultivo]['sustrato']}."
        )
    elif intencion == "consultar_temporada" and cultivo:
        respuesta = (
            f"La temporada general para {cultivo} es {base_conocimiento[cultivo]['temporada']}. "
            "Ajústala al clima de tu localidad."
        )
    elif intencion == "consultar_riego" and cultivo:
        respuesta = f"Para {cultivo} se recomienda {base_conocimiento[cultivo]['riego']}."
    elif intencion == "consultar_iluminacion" and cultivo:
        respuesta = f"El cultivo de {cultivo} requiere {base_conocimiento[cultivo]['luz']}."
    elif intencion == "consultar_sustrato" and cultivo:
        respuesta = f"Para {cultivo} utiliza un sustrato {base_conocimiento[cultivo]['sustrato']}."
    elif intencion == "consultar_problema" and problema:
        prefijo = f"En tu {cultivo}, " if cultivo else "Como orientación inicial, "
        respuesta = prefijo + problemas_frecuentes[problema] + ". Observa la evolución antes de aplicar tratamientos."
    else:
        respuesta = intenciones[intencion]["respuesta"]

    return respuesta
