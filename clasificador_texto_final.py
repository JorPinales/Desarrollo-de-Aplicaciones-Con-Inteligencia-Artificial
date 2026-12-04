"""Compara mejoras de texto y expone el clasificador para el chatbot."""

import csv
import re
import unicodedata
from functools import lru_cache
from pathlib import Path

import nltk
import numpy as np
from nltk.corpus import stopwords
from nltk.stem import SnowballStemmer
from nltk.tokenize import RegexpTokenizer
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix, f1_score, precision_score
from sklearn.model_selection import StratifiedKFold, cross_val_predict
from sklearn.pipeline import Pipeline
from sklearn.svm import LinearSVC

from datos.frases_texto_final import AMPLIACION, PRUEBA

RAIZ = Path(__file__).resolve().parent
RUTA_CORPUS = RAIZ / "datos" / "intenciones_hortiamiga.csv"
FALLBACK = "fallback"
TOKENIZADOR = RegexpTokenizer(r"[a-záéíóúñü]+")
STEMMER = SnowballStemmer("spanish")


@lru_cache(maxsize=1)
def palabras_vacias():
    carpeta_local = str(RAIZ / "tmp" / "nltk_data")
    if carpeta_local not in nltk.data.path:
        nltk.data.path.append(carpeta_local)
    return set(stopwords.words("spanish")) - {"no", "ni", "sin"}


def normalizar(texto):
    texto = unicodedata.normalize("NFKD", texto.lower().strip())
    return "".join(c for c in texto if not unicodedata.combining(c))


def preprocesar(texto):
    tokens = TOKENIZADOR.tokenize(normalizar(texto))
    vacias = palabras_vacias()
    return " ".join(STEMMER.stem(token) for token in tokens if token not in vacias)


def leer_corpus():
    with RUTA_CORPUS.open(encoding="utf-8-sig", newline="") as archivo:
        return [(fila["texto"], fila["intencion"]) for fila in csv.DictReader(archivo)]


def convertir_ejemplos(grupos):
    return [(frase, etiqueta) for etiqueta, bloque in grupos.items()
            for frase in bloque.strip().splitlines()]


def separar_columnas(filas):
    textos, etiquetas = zip(*filas)
    return np.array(textos), np.array(etiquetas)


def crear_modelo():
    return Pipeline([
        ("tfidf", TfidfVectorizer(
            preprocessor=preprocesar, tokenizer=str.split, token_pattern=None,
            ngram_range=(1, 2), sublinear_tf=True,
        )),
        ("modelo", LinearSVC(C=1.0, class_weight="balanced", random_state=42)),
    ])


def aplicar_umbral(puntajes, clases, umbral):
    orden = np.argsort(-puntajes, axis=1, kind="stable")
    mejor, segundo = orden[:, 0], orden[:, 1]
    filas = np.arange(len(puntajes))
    margen = puntajes[filas, mejor] - puntajes[filas, segundo]
    return np.where(margen < umbral, FALLBACK, clases[mejor])


def tasa_fallback(real, pred, fuera_del_dominio):
    mascara = (real == FALLBACK) if fuera_del_dominio else (real != FALLBACK)
    return float(np.mean(pred[mascara] == FALLBACK))


def ajustar_umbral(textos, etiquetas):
    cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
    puntajes = cross_val_predict(
        crear_modelo(), textos, etiquetas, cv=cv, method="decision_function",
    )
    clases = np.unique(etiquetas)
    resultados = []
    for umbral in (0.0, 0.05, 0.10, 0.15, 0.20, 0.30, 0.40, 0.50):
        pred = aplicar_umbral(puntajes, clases, umbral)
        resultados.append((
            umbral,
            f1_score(etiquetas, pred, average="macro"),
            tasa_fallback(etiquetas, pred, fuera_del_dominio=True),
            tasa_fallback(etiquetas, pred, fuera_del_dominio=False),
        ))
    # Admite hasta cinco puntos adicionales de rechazo de consultas válidas.
    limite = resultados[0][3] + 0.05
    candidatos = [fila for fila in resultados if fila[3] <= limite]
    mejor = max(candidatos, key=lambda fila: (fila[1], fila[2], -fila[0]))
    return mejor[0], resultados


def entrenar_clasificador():
    """Devuelve el modelo ampliado y el umbral elegido sin consultar la prueba."""
    textos, etiquetas = separar_columnas(leer_corpus() + convertir_ejemplos(AMPLIACION))
    umbral, _ = ajustar_umbral(textos, etiquetas)
    return crear_modelo().fit(textos, etiquetas), umbral


def predecir_intencion(texto, modelo, umbral):
    if not texto or not preprocesar(texto):
        return FALLBACK
    puntajes = modelo.decision_function([texto])
    return str(aplicar_umbral(puntajes, modelo.classes_, umbral)[0])


def validar_banco(entrenamiento, prueba):
    def claves(filas):
        return [tuple(TOKENIZADOR.tokenize(normalizar(texto))) for texto, _ in filas]

    claves_prueba = claves(prueba)
    if len(set(claves_prueba)) != len(prueba) or set(claves(entrenamiento)) & set(claves_prueba):
        raise ValueError("Hay frases repetidas en la prueba o compartidas con el entrenamiento.")


def evaluar():
    original = leer_corpus()
    ampliado = original + convertir_ejemplos(AMPLIACION)
    prueba = convertir_ejemplos(PRUEBA)
    validar_banco(ampliado, prueba)
    textos, etiquetas = separar_columnas(ampliado)
    x_test, y_test = separar_columnas(prueba)
    referencia = crear_modelo().fit(*separar_columnas(original))
    modelo = crear_modelo().fit(textos, etiquetas)
    umbral, calibracion = ajustar_umbral(textos, etiquetas)
    resultados = {
        "Original": referencia.predict(x_test),
        "Ampliado": modelo.predict(x_test),
        "Ampliado con umbral": aplicar_umbral(
            modelo.decision_function(x_test), modelo.classes_, umbral,
        ),
    }
    print(f"Entrenamiento: {len(original)} original, {len(ampliado)} ampliado. Prueba: {len(prueba)}.")
    print("Validacion (umbral, F1 macro, recall de fallback, rechazo de validas):")
    for fila in calibracion:
        print("  " + "  ".join(f"{valor:.3f}" for valor in fila))
    print(f"Umbral elegido por validacion: {umbral:.2f}")
    print("Prueba: accuracy / precision macro / F1 macro / recall fallback / rechazo validas")
    for nombre, pred in resultados.items():
        valores = (
            accuracy_score(y_test, pred),
            precision_score(y_test, pred, average="macro", zero_division=0),
            f1_score(y_test, pred, average="macro"),
            tasa_fallback(y_test, pred, fuera_del_dominio=True),
            tasa_fallback(y_test, pred, fuera_del_dominio=False),
        )
        print(f"{nombre}: " + " / ".join(f"{v:.3f}" for v in valores))

    finales = resultados["Ampliado con umbral"]
    print(classification_report(y_test, finales, zero_division=0))
    print("Matriz de confusion (orden de clases):", ", ".join(modelo.classes_))
    print(confusion_matrix(y_test, finales, labels=modelo.classes_))
    print("Intenciones prioritarias (aciertos / total en cada variante):")
    for clase in ("iniciar_huerto", "recomendar_hortaliza", FALLBACK):
        mascara = y_test == clase
        print(clase, *(f"{sum(pred[mascara] == clase)}/{sum(mascara)}" for pred in resultados.values()))


if __name__ == "__main__":
    evaluar()
