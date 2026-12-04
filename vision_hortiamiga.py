"""Preprocesamiento compartido para entrenar y servir ResNet50."""

import numpy as np
import tensorflow as tf
from tensorflow import keras
from tensorflow.keras.applications.resnet50 import preprocess_input

from agente_hortiamiga import PrediccionVisual


TAMANO = (224, 224)


def redimensionar_rgb(imagen):
    return tf.image.resize(imagen, TAMANO, method="bilinear")


def decodificar_foto(contenido):
    rgb = tf.io.decode_image(contenido, channels=3, expand_animations=False)
    rgb.set_shape([None, None, 3])
    return redimensionar_rgb(rgb)


@keras.utils.register_keras_serializable(package="HortiAmiga")
class PreprocesamientoResNet(keras.layers.Layer):
    def call(self, entradas):
        return preprocess_input(entradas)


def crear_clasificador_visual(modelo, clases):
    if modelo.output_shape[-1] != len(clases):
        raise ValueError("El archivo de clases no corresponde a la salida de ResNet50.")

    def clasificar(contenido):
        foto = decodificar_foto(contenido)[None, ...]
        puntajes = modelo(foto, training=False).numpy()[0]
        indice = int(np.argmax(puntajes))
        return PrediccionVisual(clases[indice], float(puntajes[indice]))

    return clasificar
