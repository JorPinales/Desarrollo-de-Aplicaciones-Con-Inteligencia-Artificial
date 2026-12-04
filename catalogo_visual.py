"""Clases conjuntas de cultivo y condición. El orden define las salidas de ResNet50."""

from dataclasses import dataclass


@dataclass(frozen=True)
class ClaseVisual:
    tfds: str
    cultivo: str
    condicion: str
    consejo: str


SANA = "Revisa también las hojas inferiores y observa si aparecen manchas nuevas."
TEMPRANO = "Riega al pie de la planta y deja espacio para que circule el aire."
TARDIO = "Si el daño avanza rápido o también aparece en tallos, consulta un servicio fitosanitario."
BACTERIANA = "Evita tocar las hojas húmedas y limpia las herramientas antes de usarlas en otras plantas."

# Los cuatro identificadores iniciales conservan la compatibilidad con el modelo de jitomate.
CLASES = {
    "saludable": ClaseVisual("Tomato___healthy", "jitomate", "hoja saludable", SANA),
    "tizon_temprano": ClaseVisual("Tomato___Early_blight", "jitomate", "tizón temprano",
        "Riega al pie del jitomate y deja espacio entre las plantas para que circule el aire."),
    "tizon_tardio": ClaseVisual("Tomato___Late_blight", "jitomate", "tizón tardío", TARDIO),
    "mancha_bacteriana": ClaseVisual("Tomato___Bacterial_spot", "jitomate", "mancha bacteriana", BACTERIANA),
    "papa_saludable": ClaseVisual("Potato___healthy", "papa", "hoja saludable", SANA),
    "papa_tizon_temprano": ClaseVisual("Potato___Early_blight", "papa", "tizón temprano", TEMPRANO),
    "papa_tizon_tardio": ClaseVisual("Potato___Late_blight", "papa", "tizón tardío", TARDIO),
    "pimiento_saludable": ClaseVisual("Pepper,_bell___healthy", "pimiento morrón", "hoja saludable", SANA),
    "pimiento_mancha_bacteriana": ClaseVisual("Pepper,_bell___Bacterial_spot", "pimiento morrón", "mancha bacteriana", BACTERIANA),
    "fresa_saludable": ClaseVisual("Strawberry___healthy", "fresa", "hoja saludable", SANA),
    "fresa_quemadura_foliar": ClaseVisual("Strawberry___Leaf_scorch", "fresa", "quemadura foliar",
        "Fotografía las hojas de fresa afectadas y revisa si aparecen manchas en el crecimiento nuevo."),
}
