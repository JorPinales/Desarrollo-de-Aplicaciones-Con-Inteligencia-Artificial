"""Pares de entrenamiento y banco de evaluación para la segunda iteración."""

PARES_ENTRENAMIENTO = [
    ("consultar_riego", "¿Cuánta agua necesita mi jitomate?", "¿Cuánta agua lleva la salsa de jitomate?"),
    ("consultar_riego", "¿Cada cuánto echo agua al semillero?", "¿Cada cuánto echo agua al depósito de la cafetera?"),
    ("consultar_riego", "¿Tengo que regar la menta por la tarde?", "¿Tengo que tomar agua por la tarde antes de correr?"),
    ("consultar_riego", "¿Cuándo le pongo agua a mi cultivo de cilantro?", "¿Cuándo le pongo agua al caldo de cilantro?"),
    ("consultar_iluminacion", "¿Qué luz necesita mi lechuga?", "¿Qué luz compro para mi escritorio?"),
    ("consultar_iluminacion", "¿Cuántas horas de luz debe recibir el cilantro?", "¿Cuántas horas puedo dejar encendida la lámpara del acuario?"),
    ("consultar_iluminacion", "¿Puedo dejar las plántulas bajo la luz de la ventana?", "¿Puedo dejar la cámara cerca de la ventana para aprovechar la luz?"),
    ("consultar_iluminacion", "¿El sol de la mañana basta para cultivar rábano?", "¿El sol de la mañana basta para secar la ropa?"),
    ("consultar_sustrato", "¿Cómo mejoro el drenaje de la jardinera?", "¿Cómo mejoro el drenaje del baño?"),
    ("consultar_sustrato", "¿Qué mezcla de tierra uso para el semillero?", "¿Qué mezcla uso para pintar una pared color tierra?"),
    ("consultar_sustrato", "¿Qué material agrego a la tierra de mis hortalizas?", "¿Qué material agrego a la maqueta para simular tierra?"),
    ("consultar_temporada", "¿Cuándo empieza la siembra de acelga?", "¿Cuándo empieza la temporada de rebajas?"),
    ("consultar_temporada", "¿En qué mes siembro semillas de ejote?", "¿En qué mes hay que pagar el seguro del coche?"),
    ("consultar_temporada", "¿En qué temporada conviene plantar pepino?", "¿En qué temporada sale más barato viajar?"),
    ("consultar_problema", "A mi chile le salieron manchas cafés en las hojas", "A mi mantel le salieron manchas cafés"),
    ("consultar_problema", "¿Por qué mi lechuga amaneció marchita?", "¿Por qué la lechuga de mi ensalada sabe amarga?"),
    ("consultar_problema", "Hay bichitos en el reverso de las hojas del pepino", "¿Cómo quito una mancha de pepino de la tabla de cocina?"),
    ("consultar_problema", "Las hojas de mi planta de frijol se ven mordidas", "¿Qué hago con las hojas rotas de mi cuaderno?"),
    ("recomendar_hortaliza", "¿Qué cultivo me recomiendas para una terraza?", "¿Qué silla me recomiendas para una terraza?"),
    ("recomendar_hortaliza", "¿Qué verdura cabe en un contenedor angosto?", "¿Qué escritorio cabe en un cuarto angosto?"),
    ("recomendar_hortaliza", "¿Qué me sugieres cultivar en una caja de madera?", "¿Qué me sugieres guardar en una caja de madera?"),
    ("iniciar_huerto", "¿Qué materiales compro para montar un huerto en la ventana?", "¿Qué materiales compro para montar una cortina en la ventana?"),
    ("iniciar_huerto", "¿Cómo acondiciono la azotea para empezar un huerto?", "¿Cómo acondiciono la azotea para una reunión?"),
    ("iniciar_huerto", "¿Por dónde empiezo un proyecto de huerto comunitario?", "¿Por dónde empiezo un proyecto de fotografía comunitaria?"),
]

PRUEBA_CONTRASTES = {
    "saludo": """
Qué onda, ¿hay alguien ahí?
Hola, Horti, un placer saludarte
Muy buenas por acá
Saludos desde mi balcón
Holaa, ¿me lees?
¿Cómo te va, HortiAmiga?
""",
    "despedida": """
Muchas gracias, me desconecto
Chao, hasta el próximo día
Lo dejamos aquí por hoy
Listo, me sirvió la ayuda
Te agradezco mucho, hasta luego
Bueno, Horti, ahí nos vemos
""",
    "iniciar_huerto": """
¿Por dónde arranco para hacer un rincón de verduras en mi patio?
Quiero montar un huerto en unas cubetas, ¿qué materiales junto?
¿Cómo preparo un espacio de cultivo desde el principio?
¿Me orientas con la instalación de un huerto en mi casa?
Nunca he armado un huerto, ¿cómo comienzo?
¿Qué pasos sigo para poner mi primer huertito?
""",
    "recomendar_hortaliza": """
¿Qué hortalizas serían una buena elección para mi repisa?
¿Cuál verdura me sugieres sembrar en un bote?
Tengo poco sitio para cultivar, ¿qué planta comestible elijo?
¿Qué hierba para cocinar puedo plantar junto al vidrio?
¿Qué puedo cultivar en un cajoncito de madera?
¿Qué verdura crece bien en una cubeta?
""",
    "consultar_temporada": """
¿Cuándo me toca sembrar acelgas?
¿Todavía puedo plantar en estos meses de frío?
¿Qué mes es mejor para poner semillas de pepino?
¿Hay una época indicada para empezar la siembra de frijoles?
¿En qué momento del año se planta la cebolla?
¿Puedo sembrar el jitomate antes de que llegue la primavera?
""",
    "consultar_riego": """
¿Cuánto líquido le pongo a la jardinera de menta?
¿Riego el semillero ahora o mañana?
¿Qué tan seguido debo echar agua a los brotes?
¿Ajusto el riego si el sustrato se queda mojado?
¿Cuántos riegos necesita mi mata de chile a la semana?
¿Cada cuánto le doy agüita a las zanahorias?
""",
    "consultar_iluminacion": """
¿Basta el resplandor de la mañana para el perejil?
¿Le sirve a mi acelga un lugar con media sombra?
¿Cuántas oras de luz requiere el rábanito?
¿Dónde pongo el chile para que le llegue más claridad?
¿Mi cilantro recibe suficiente luz con una ventana al norte?
¿Las plantitas toleran que les pegue el sol fuerte?
""",
    "consultar_sustrato": """
¿La turba sirve como parte de la mezcla para sembrar?
¿Qué tierra pongo en el cajón donde voy a cultivar?
¿Con qué material aflojo el sustrato de mis macetas?
¿Puedo usar composta en la jardinera de acelgas?
¿Qué hago para que la mezcla de la maceta no se apelmace?
¿Qué tipo de substrato le conviene al jitomate?
""",
    "consultar_problema": """
Mi mata tiene puntitos amarillos por toda la hoja
La acelga se me puso flácida y perdió vigor
Veo agujeros en las hojas nuevas de mi cultivo
El jitomte tiene manchas negras en el tallo
Encontré una pelusita blanca sobre las hojas de mi menta
¿Por qué se están secando las puntas de mi cilantro?
""",
    "fallback": """
¿Qué pila necesito para la lámpara del patio?
¿Cuánta agua se le pone al arroz con jitomate?
¿Cómo pongo un estante en la terraza?
¿Qué iluminación recomiendas para un video casero?
¿En qué temporada conviene comprar útiles escolares?
¿Qué hago si el papel de la impresora sale con manchas?
¿Qué pintura me recomiendas para las macetas decorativas?
¿Cuándo toca limpiar el filtro del dispensador de agua?
¿Qué libro corto me recomiendas para las vacaciones?
¿Por dónde empiezo si quiero aprender a tejer?
¿Cómo se prepara una ensalada con acelga?
¿Me ayudas a quitar tierra seca de mis tenis?
¿Cuántas horas al sol dejo la ropa para que se seque?
¿Se puede arreglar un atasco en el desagüe de la cocina?
¿Qué color de luz combina con los muebles del balcón?
¿En qué mes empiezan las inscripciones al gimnasio?
¿Cómo se quita la humedad del parabrisas?
¿Qué audio me sugieres para un video sobre plantas?
""",
}
