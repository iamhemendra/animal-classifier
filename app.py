import json
import numpy as np
import gradio as gr
import tensorflow as tf
from PIL import ImageOps

model = tf.keras.models.load_model('model/animal_classifier.keras')
classes = json.load(open('model/classes.json'))

def predict(img):
    if img is None:
        return {}
    img = ImageOps.exif_transpose(img).convert('RGB')
    x = tf.image.resize(np.array(img), (224, 224))[None]
    probs = model.predict(x, verbose=0)[0]
    return {c: float(p) for c, p in zip(classes, probs)}

gr.Interface(predict, gr.Image(type='pil'), gr.Label(num_top_classes=3),
             title='Animal Image Classifier').launch()
