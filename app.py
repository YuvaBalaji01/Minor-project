from flask import Flask, request, jsonify
from flask_cors import CORS
import tensorflow as tf
import numpy as np
import cv2

app = Flask(__name__)
CORS(app)

# Load models
classifier = tf.keras.models.load_model("plant_classifier.keras")
rice_model = tf.keras.models.load_model("rice_disease.keras")
wheat_model = tf.keras.models.load_model("wheat_disease.keras")

IMG_SIZE = 224

PLANT_CLASSES = ["Rice", "Wheat"]

RICE_CLASSES = ["Bacterial leaf blight", "Brown spot", "Leaf smut"]
WHEAT_CLASSES = ["Healthy", "Septoria", "Stripe Rust"]

def preprocess(img):
    img = cv2.resize(img, (IMG_SIZE, IMG_SIZE))
    img = img / 255.0
    img = np.expand_dims(img, axis=0)
    return img

@app.route("/predict", methods=["POST"])
def predict():
    file = request.files["file"]

    file_bytes = np.frombuffer(file.read(), np.uint8)
    img = cv2.imdecode(file_bytes, cv2.IMREAD_COLOR)

    img = preprocess(img)

    # Step 1: classify plant
    plant_pred = classifier.predict(img)
    plant_idx = int(plant_pred > 0.5)
    plant_name = PLANT_CLASSES[plant_idx]

    # Step 2: disease prediction
    if plant_name == "Rice":
        pred = rice_model.predict(img)
        disease = RICE_CLASSES[np.argmax(pred)]
    else:
        pred = wheat_model.predict(img)
        disease = WHEAT_CLASSES[np.argmax(pred)]

    return jsonify({
        "plant": plant_name,
        "disease": disease
    })

if __name__ == "__main__":
    app.run(debug=True)