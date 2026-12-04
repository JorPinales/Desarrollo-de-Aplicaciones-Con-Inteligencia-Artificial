"""Ejemplos redactados para el experimento de texto de HortiAmiga."""

AMPLIACION = {
    "iniciar_huerto": """
¿Cómo armo un huerto en el balcón desde cero?
¿Qué equipo básico necesito para montar un huerto?
Quiero instalar un huerto, ¿qué preparo primero?
No sé cómo organizar las macetas para arrancar mi huerto
¿Qué herramientas hacen falta para iniciar un huerto?
¿Cómo adecúo el patio para poner un huerto?
¿Qué pasos sigo para montar un huerto en una azotea?
Tengo un balcón vacío y quiero convertirlo en huerto
¿Cuáles son los materiales básicos de un huerto casero?
Quiero montar un huerto con recipientes reciclados, ¿por dónde arranco?
Ayúdame a organizar el espacio antes de montar el huerto
Necesito preparar una zona de cultivo en mi terraza
¿Cómo distribuyo los recipientes para armar un huerto?
¿Cómo pongo en marcha un huerto en un departamento?
¿Qué debo tener listo para instalar el huerto?
¿Cómo diseño la distribución inicial de mi huerto?
Quiero un plan para preparar mi primer espacio de cultivo
¿Cómo acondiciono la ventana antes de poner un huerto?
""",
    "recomendar_hortaliza": """
¿Me sugieres una verdura para cultivar en una jardinera?
Tengo un balcón minúsculo, ¿qué hortalizas caben?
Busco algo comestible que pueda plantar en una maceta
¿Qué verduras son buenas para una terraza pequeña?
¿Qué planta me recomiendas para un recipiente poco profundo?
¿Qué cultivo elegirías para un huerto de ventana?
¿Qué hierbas comestibles me sugieres sembrar?
¿Qué especie puedo plantar si solo tengo una jardinera?
Quiero escoger entre lechuga y rábano para mi balcón
¿Qué hortalizas me sugieres para aprovechar mi azotea?
Dame nombres de verduras fáciles de cultivar
¿Qué cultivo quedaría bien en una jardinera estrecha?
¿Qué plantas comestibles me conviene elegir para un patio?
Necesito ideas de hortalizas que quepan en recipientes pequeños
¿Qué verdura puedo cultivar sin ocupar todo el balcón?
Busco hortalizas para sembrar en un espacio reducido
¿Qué tipo de verdura pondrías en una jardinera?
Quiero ideas para elegir qué cultivar en casa
""",
    "fallback": """
¿Qué podcast me recomiendas para el viaje?
¿Qué libro me sugieres para el club de lectura?
Quiero empezar a aprender guitarra, ¿qué necesito?
¿Cómo organizo mi primer torneo de ajedrez?
¿Qué zapatos caben en una maleta pequeña?
¿Cómo armo una computadora desde cero?
¿Qué navegador me conviene instalar?
¿Qué pasos sigo para abrir una cuenta de correo?
¿Cuándo empieza el semestre de la universidad?
¿Cuánta agua lleva la masa del pan?
¿Cómo ajusto la luz de la pantalla?
¿Qué hago si salen manchas en mi camisa?
¿Cuándo se estrena la próxima película?
¿Qué herramientas necesito para arreglar mi bicicleta?
¿Qué actividades puedo hacer en una tarde libre?
¿Qué curso me recomiendas para aprender dibujo?
¿Cuándo debo renovar el pasaporte?
¿Cómo quito las manchas de la alfombra?
¿Qué plantas artificiales combinan con mis cortinas?
¿Qué puedo preparar para cenar con jitomate?
¿Cómo arreglo el drenaje del lavabo?
¿Cómo cultivo una audiencia en redes sociales?
""",
    "consultar_sustrato": """
¿Qué pongo en la mezcla para que no se compacte?
¿Qué tipo de tierra va en una jardinera de lechuga?
¿Puedo mezclar fibra de coco con composta para la maceta?
¿Cómo hago más porosa la mezcla donde planto?
¿Qué material añado al sustrato para que drene mejor?
¿Qué tierra retiene humedad sin apelmazarse?
""",
    "consultar_riego": """
¿Cómo sé si ya le toca agua a mi jitomate?
¿Cada cuántos días debo humedecer la tierra de mi maceta?
¿Con qué frecuencia riego si la superficie se seca rápido?
¿Mejor riego poco y seguido o más espaciado?
¿Aumento el riego de la maceta si hace calor?
¿Qué cantidad de agua le echo al cilantro?
""",
    "consultar_temporada": """
¿Qué meses son adecuados para germinar jitomate?
¿En qué estación conviene comenzar la siembra de chile?
¿Todavía estoy a tiempo de sembrar antes del invierno?
¿Qué fecha me conviene para plantar lechuga?
¿Cuál es la época de siembra de la menta?
¿Puedo plantar cilantro cuando empieza el otoño?
""",
}

# Banco fijo redactado aparte. Se usa únicamente para la evaluación final.
PRUEBA = {
    "saludo": """
Buenas, HortiAmiga, ¿cómo andas?
Buen día, pasaba a saludarte
Hey, ¿qué tal va tu día?
Hola, ¿andas por aquí?
Qué gusto encontrarte, amiga
Buenas noches, un gusto
""",
    "despedida": """
Hasta mañana, HortiAmiga
Me retiro, te agradezco la orientación
Ya resolví mi duda, muchas gracias
Por hoy acabamos, cuídate
Hasta otro día, me sirvió mucho
Te agradezco, me voy
""",
    "iniciar_huerto": """
Tengo una terraza desocupada y quiero montar mi primer huerto
¿Qué debo conseguir antes de poner en marcha un huerto urbano?
¿Por dónde arranco si nunca he instalado un huerto?
Quiero montar un rincón de cultivo en el patio, ¿cuál sería el primer paso?
¿Cómo preparo mi departamento para comenzar un huerto?
¿Me ayudas a armar un plan para instalar un huerto casero?
""",
    "recomendar_hortaliza": """
¿Qué verdura podría poner en un tiesto chico?
¿Me das tres opciones de hortalizas para una terraza?
¿Cuál planta comestible me aconsejas para el alféizar?
Tengo una jardinera angosta, ¿qué especie cabe?
¿Qué hortaliza escogerías para un patio con poco espacio?
Busco una verdura fácil de cultivar en un recipiente
""",
    "consultar_temporada": """
¿En qué mes arranco con la siembra de chiles?
¿La lechuga se puede plantar al terminar el verano?
¿Cuál sería la mejor fecha para sembrar menta?
¿Qué estación le va mejor al jitomate para germinar?
¿Ya pasó la época para sembrar rábano?
¿Conviene plantar zanahoria a principios del otoño?
""",
    "consultar_riego": """
¿Le echo agua al chile todos los días o alterno?
¿Le toca riego al cilantro si la tierra sigue húmeda?
¿Cuánta agua le pongo a una maceta de rábano?
¿En qué momento del día riego la menta?
¿Cómo ajusto la frecuencia de riego de la lechuga con el calor?
¿Cuándo vuelvo a echarle agua al jitomate?
""",
    "consultar_iluminacion": """
¿La albahaca aguanta con sol solo por la mañana?
¿Pongo el chile a pleno sol o en semisombra?
¿A la menta le basta la claridad de una ventana?
Mi balcón casi no recibe luz, ¿le sirve al cilantro?
¿Cuántas horas de luz le doy a la lechuga?
¿El jitomate puede crecer con sol indirecto?
""",
    "consultar_sustrato": """
¿Qué mezcla de tierra va bien en una maceta de rábanos?
¿Puedo poner fibra de coco en el sustrato?
¿La lechuga necesita composta mezclada con la tierra?
¿Cómo preparo una mezcla que deje salir el exceso de agua?
¿Qué le agrego al sustrato para que quede suelto?
¿Qué tipo de tierra uso para una maceta de menta?
""",
    "consultar_problema": """
Veo mosquitas blancas debajo de las hojas del chile
El jitomate amaneció con manchas rojizas en el follaje
Las hojas del cilantro se ven caídas y secas
Encontré bichitos verdes pegados al tallo
Mi albahaca está perdiendo hojas y se ven amarillas
La lechuga dejó de crecer y sus hojas se están deformando
""",
    "fallback": """
¿Qué celular me sugieres para grabar videos?
¿Cómo empiezo un negocio de repostería?
¿Qué serie corta puedo ver este fin de semana?
¿Cuándo abre el registro para el maratón?
¿Cómo quito una mancha de café del sillón?
¿Qué foco compro para iluminar mi escritorio?
¿Cuánta agua se usa para preparar gelatina?
¿Qué materiales necesito para construir un librero?
¿Cómo cierro mi sesión en la plataforma escolar?
¿Qué receta de salsa de jitomate puedo preparar hoy?
¿Qué base de datos necesito para mi tarea de computación?
¿Cómo automatizo las luces de mi habitación?
""",
}
