"""Arsitektur dan inferensi model terbaik: MobileNetV2 Fine-tuning 1 blok."""
import json
from pathlib import Path

import numpy as np
import tensorflow as tf

MODEL_DIR = Path(__file__).parent / 'model'


def load_model():
    info = json.loads((MODEL_DIR / 'model_info.json').read_text())
    # arsitektur harus sama persis dengan saat training di notebook
    base = tf.keras.applications.MobileNetV2(input_shape=(224, 224, 3), include_top=False, weights=None)
    base.trainable = False
    inputs = tf.keras.Input((224, 224, 3))
    x = tf.keras.layers.Rescaling(1. / 127.5, offset=-1)(inputs)
    x = base(x, training=False)
    x = tf.keras.layers.GlobalAveragePooling2D()(x)
    x = tf.keras.layers.Dense(128, activation='relu')(x)
    outputs = tf.keras.layers.Dense(len(info['classes']), activation='softmax')(x)
    model = tf.keras.Model(inputs, outputs)
    model.load_weights(MODEL_DIR / 'model.weights.h5')
    return model, info


def predict(model, image_bytes):
    """Preprocessing sama dengan data pipeline training. Mengembalikan probabilitas tiap kelas."""
    img = tf.io.decode_image(image_bytes, channels=3, expand_animations=False)
    img = tf.cast(tf.image.resize(img, (224, 224)), tf.uint8)
    batch = tf.cast(img, tf.float32)[None]
    return np.asarray(model(batch, training=False))[0]
