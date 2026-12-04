# 🌱 HortiAmiga

Asistente multimodal en español para personas que empiezan un huerto urbano. Permite consultar qué sembrar, resolver dudas de cuidado y adjuntar fotos de hojas de **jitomate, papa, pimiento morrón y fresa** para recibir orientación inicial.

**Proyecto final de Desarrollo de Aplicaciones con Inteligencia Artificial · Universidad Tecmilenio**  
Jorge Alberto Pinales Márquez

> **Demo web:** `[Agregar URL pública verificada]`  
> **Cuaderno reproducible:** [HortiAmiga en Google Colab](HortiAmiga_Final_Entrenamiento_y_API.ipynb)

## 🪴 Qué puedes probar

- **Elegir qué sembrar.** Escribe «¿Qué puedo sembrar en una maceta pequeña?», responde «6 horas» y elige «lechuga». Después pregunta «¿Y cómo la riego?».
- **Decidir cuándo regar.** Pregunta «¿Cómo riego mi albahaca?» y responde «todavía húmeda» cuando el asistente te pregunte por la tierra.
- **Analizar una hoja.** Adjunta una foto JPG o PNG. HortiAmiga indica el cultivo y la condición que más se parecen a la imagen, muestra el puntaje del modelo y ofrece una recomendación inmediata. Si pregunta por la evolución, prueba «solo en esas hojas» y después «ahora aparecen en otras hojas».

| Cultivo | Condiciones del clasificador visual |
| --- | --- |
| Jitomate | Saludable, tizón temprano, tizón tardío y mancha bacteriana |
| Papa | Saludable, tizón temprano y tizón tardío |
| Pimiento morrón | Saludable y mancha bacteriana |
| Fresa | Saludable y quemadura foliar |

## 🏗️ Arquitectura

```mermaid
flowchart LR
    U[Usuario] <-->|Texto, foto y respuesta| S[Streamlit]
    S <-->|HTTP y cookie de sesión| F[API REST con Flask]
    F <--> A[Agente reactivo con estado]
    A <--> T[TF-IDF y SVM lineal]
    A <--> V[ResNet50]
    A <--> B[Base de conocimiento]
```

El **módulo de NLP** normaliza el texto, tokeniza, filtra palabras vacías y aplica stemming en español al canal de palabras. Combina TF-IDF de palabras y caracteres con una SVM lineal para clasificar diez intenciones. El entrenamiento usa **374 frases** y la evaluación final usa **72 consultas**.

El **módulo de visión** clasifica once combinaciones de cultivo y condición. Usa ResNet50 preentrenada en ImageNet y ajustada con imágenes de PlantVillage. El cuaderno guarda el orden de las clases junto con el modelo.

El **agente** elige qué información usar según la entrada y el estado de la conversación. Puede vincular «6 horas» con la maceta mencionada o «solo en esas hojas» con la foto previa. Streamlit conserva una sesión HTTP por conversación y Flask registra el método, el estado HTTP, el identificador y la duración de cada solicitud.

## 📊 Resultados del proyecto final

| Componente | Tamaño de prueba | Exactitud | Precisión macro | Recall macro | F1 macro |
| --- | ---: | ---: | ---: | ---: | ---: |
| Texto · SVM con pares y caracteres | 72 consultas | 80.56 % | 81.94 % | 88.89 % | 84.06 % |
| Visión · ResNet50 con ajuste fino | 1,172 imágenes | 97.01 % | 97.36 % | 95.43 % | 96.20 % |

El cuaderno registró **8 de 8 verificaciones de la API**. Cubren estado del servicio, texto, inferencia visual, interacción multimodal, seguimiento, imagen inválida, entrada vacía y reinicio.

El clasificador textual recuperó **7 de 18** consultas fuera de alcance con la clase `fallback`. En visión, **papa saludable** tuvo el menor recall, con **17 aciertos de 23**. Las métricas visuales corresponden a la prueba retenida de PlantVillage. El puntaje individual expresa la salida del modelo entre las once clases y sirve para orientar la observación.

## 🚀 Ejecutar con Google Colab

1. Descarga el [notebook final](HortiAmiga_Final_Entrenamiento_y_API.ipynb), ábrelo en Google Colab y selecciona GPU para entrenar ResNet50.
2. Ejecuta las celdas en orden. Usa `MODO_RAPIDO = False` para reproducir la evaluación completa o `True` para comprobar el flujo con menos imágenes y épocas.
3. Ejecuta la **sección 6** para iniciar Flask y correr las pruebas. Activa `PROBAR_FOTO_PROPIA` para analizar una foto desde el cuaderno.
4. Para una demo temporal, activa `PUBLICAR_DEMO` en la **sección 7** en un entorno compatible con el uso de la interfaz web. Abre la URL que genera Cloudflare y prueba texto y foto. La URL temporal depende de que Streamlit, Flask y el túnel sigan activos.
5. Activa `DESCARGAR` en la **sección 8** para guardar el ZIP con la SVM, ResNet50, el mapa de clases, las métricas y las evidencias de ejecución.

La interfaz admite un backend separado mediante `HORTIAMIGA_API_URL`. Para publicarla en Streamlit Community Cloud, configura esa variable con la URL accesible de Flask.

## 🔌 API REST

| Método y ruta | Qué hace |
| --- | --- |
| `GET /health` | Comprueba el estado del servicio e identifica los modelos. |
| `POST /chat` | Recibe JSON con `texto` o formulario multipart con `imagen` y texto opcional. Devuelve la respuesta del agente y el estado de la conversación. |
| `POST /predict` | Recibe `imagen` en formato multipart y devuelve la clase y el puntaje visual. |
| `POST /chat/reiniciar` | Limpia el contexto asociado a la sesión HTTP. |

La API admite fotos JPG y PNG de hasta 5 MiB y mensajes de hasta 1,000 caracteres.

## 📁 Archivos principales

| Archivo o carpeta | Contenido |
| --- | --- |
| [Notebook final](HortiAmiga_Final_Entrenamiento_y_API.ipynb) | Entrenamiento, evaluación, API, demo y exportación. |
| [agente_hortiamiga.py](agente_hortiamiga.py) | Coordinación de los modelos y seguimiento conversacional. |
| [api_hortiamiga.py](api_hortiamiga.py) y [app_streamlit.py](app_streamlit.py) | API Flask e interfaz web. |
| [clasificador_texto_final.py](clasificador_texto_final.py) y [experimento_precision_texto.py](experimento_precision_texto.py) | NLP, entrenamiento y comparación de variantes de la SVM. |
| [catalogo_visual.py](catalogo_visual.py) y [vision_hortiamiga.py](vision_hortiamiga.py) | Clases, recomendaciones visuales y preprocesamiento compartido. |
| [datos/](datos/) y [pruebas/](pruebas/) | Corpus y pruebas del contrato HTTP. |

## 🔍 Alcance y mejoras

HortiAmiga ofrece orientación educativa. Una foto puede parecerse a una clase del catálogo incluso si muestra otro cultivo o una condición diferente. Los siguientes pasos son evaluar fotos de huertos reales, mejorar la detección de preguntas fuera de alcance y medir el seguimiento en conversaciones más largas.

## 📚 Referencias

- [PlantVillage · TensorFlow Datasets](https://www.tensorflow.org/datasets/catalog/plant_village)
- [ResNet50 · Keras](https://keras.io/api/applications/resnet/)
- [Cultivo de hortalizas en macetas · University of Maryland Extension](https://extension.umd.edu/resource/growing-vegetables-containers-and-salad-tables)
- [Riego de plantas en maceta · University of Minnesota Extension](https://extension.umn.edu/garden-and-home/yard-and-garden/gardening-in-minnesota/fertilizing-and-watering-container-plants)
- [Despliegue en Streamlit Community Cloud](https://docs.streamlit.io/deploy/streamlit-community-cloud/deploy-your-app) y [Cloudflare Quick Tunnels](https://developers.cloudflare.com/tunnel/get-started/quick-tunnels/)
