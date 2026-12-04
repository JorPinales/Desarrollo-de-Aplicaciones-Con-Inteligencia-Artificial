"""Evalúa pares difíciles, interrogativos y n-gramas de caracteres."""

from functools import lru_cache

import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics import accuracy_score, f1_score, precision_score
from sklearn.model_selection import StratifiedGroupKFold, cross_val_predict
from sklearn.pipeline import FeatureUnion

from clasificador_texto_final import (
    FALLBACK, STEMMER, TOKENIZADOR, convertir_ejemplos, crear_modelo, leer_corpus,
    normalizar, palabras_vacias, separar_columnas, validar_banco,
)
from datos.contrastes_texto import PARES_ENTRENAMIENTO, PRUEBA_CONTRASTES
from datos.frases_texto_final import AMPLIACION, PRUEBA

INTERROGATIVOS = frozenset({
    "que", "cual", "cuales", "como", "cuando", "donde",
    "cuanto", "cuanta", "cuantos", "cuantas",
})

VARIANTES = {
    "Referencia": (False, False, False),
    "Solo pares": (True, False, False),
    "Pares + interrogativos": (True, True, False),
    "Pares + caracteres": (True, False, True),
    "Pares + interrogativos + caracteres": (True, True, True),
}


@lru_cache(maxsize=1)
def vacias_con_interrogativos():
    return palabras_vacias() - INTERROGATIVOS


def conservar_interrogativos(texto):
    vacias = vacias_con_interrogativos()
    return " ".join(
        token if token in INTERROGATIVOS else STEMMER.stem(token)
        for token in TOKENIZADOR.tokenize(normalizar(texto)) if token not in vacias
    )


def crear_variante(interrogativos, caracteres):
    modelo = crear_modelo()
    palabras = modelo.named_steps["tfidf"]
    if interrogativos:
        palabras.set_params(preprocessor=conservar_interrogativos)
    if caracteres:
        vectorizador_caracteres = TfidfVectorizer(
            analyzer="char_wb", preprocessor=normalizar,
            ngram_range=(3, 5), min_df=2, sublinear_tf=True,
        )
        modelo.set_params(tfidf=FeatureUnion(
            [("palabras", palabras), ("caracteres", vectorizador_caracteres)],
        ))
    return modelo


def corpus_con_pares():
    base = leer_corpus() + convertir_ejemplos(AMPLIACION)
    filas = list(base)
    grupos = list(range(len(base)))
    for grupo, (intencion, consulta_huerto, consulta_fuera) in enumerate(
        PARES_ENTRENAMIENTO, start=len(base),
    ):
        filas.extend([(consulta_huerto, intencion), (consulta_fuera, FALLBACK)])
        grupos.extend([grupo, grupo])
    return filas, np.array(grupos), len(base)


def seleccionar_variante(textos, etiquetas, grupos):
    """Selecciona con precisión macro fuera de pliegue dentro del entrenamiento."""
    validacion = StratifiedGroupKFold(n_splits=5, shuffle=True, random_state=42)
    particiones = list(validacion.split(textos, etiquetas, grupos))
    puntuaciones = {}
    for nombre, (pares, interrogativos, caracteres) in VARIANTES.items():
        if not pares:
            continue
        predicciones = cross_val_predict(
            crear_variante(interrogativos, caracteres), textos, etiquetas, cv=particiones,
        )
        puntuaciones[nombre] = (
            precision_score(etiquetas, predicciones, average="macro", zero_division=0),
            f1_score(etiquetas, predicciones, average="macro", zero_division=0),
        )
    return max(puntuaciones, key=puntuaciones.get), puntuaciones


def entrenar_variante_validada():
    """Devuelve el clasificador candidato y su nombre para probar la integración."""
    filas, grupos, _ = corpus_con_pares()
    textos, etiquetas = separar_columnas(filas)
    elegida, _ = seleccionar_variante(textos, etiquetas, grupos)
    _, interrogativos, caracteres = VARIANTES[elegida]
    return crear_variante(interrogativos, caracteres).fit(textos, etiquetas), elegida


def evaluar():
    filas, grupos, n_base = corpus_con_pares()
    prueba = convertir_ejemplos(PRUEBA_CONTRASTES)
    validar_banco(filas + convertir_ejemplos(PRUEBA), prueba)
    textos, etiquetas = separar_columnas(filas)
    nombre_elegido, puntuaciones = seleccionar_variante(textos, etiquetas, grupos)
    print(f"Entrenamiento: {n_base} de referencia, {len(filas)} con pares. Prueba: {len(prueba)}.")
    print("Validacion sobre el corpus con pares: precision macro / F1 macro")
    for nombre, (precision, f1) in puntuaciones.items():
        print(f"{nombre}: {precision:.4f} / {f1:.4f}")
    print(f"Candidata elegida por validacion: {nombre_elegido}")

    x_test, y_test = separar_columnas(prueba)
    fuera = y_test == FALLBACK
    print("Prueba: accuracy / precision macro / F1 macro / fuera detectadas / validas a fallback")
    for nombre, (pares, interrogativos, caracteres) in VARIANTES.items():
        n = len(filas) if pares else n_base
        modelo = crear_variante(interrogativos, caracteres).fit(textos[:n], etiquetas[:n])
        pred = modelo.predict(x_test)
        aciertos_fuera = np.count_nonzero((pred == FALLBACK) & fuera)
        rechazos_validos = np.count_nonzero((pred == FALLBACK) & ~fuera)
        print(
            f"{nombre}: {accuracy_score(y_test, pred):.4f} / "
            f"{precision_score(y_test, pred, average='macro', zero_division=0):.4f} / "
            f"{f1_score(y_test, pred, average='macro', zero_division=0):.4f} / "
            f"{aciertos_fuera}/{fuera.sum()} / {rechazos_validos}/{(~fuera).sum()}"
        )


if __name__ == "__main__":
    evaluar()
