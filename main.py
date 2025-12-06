from flask import Flask, request, jsonify
import tensorflow as tf
import numpy as np
from PIL import Image

app = Flask(__name__)

model = tf.keras.models.load_model("models/final_model.keras")

CLASS_NAMES = ["cat", "dog"]

IMAGE_SIZE = (128, 128)

@app.route("/", methods=["GET"])
def home():
    return "Cats & Dogs Classification API is running!"

@app.route("/predict", methods=["POST"])
def predict():
    if "file" not in request.files:
        return jsonify({"error": "No file uploaded"}), 400

    file = request.files["file"]

    img = Image.open(file).convert("RGB")
    img = img.resize(IMAGE_SIZE)
    img_array = np.expand_dims(np.array(img) / 255.0, axis=0)

    prediction = model.predict(img_array)[0][0]

    label = CLASS_NAMES[1] if prediction >= 0.5 else CLASS_NAMES[0]
    confidence = float(prediction) if prediction >= 0.5 else float(1 - prediction)

    return jsonify({
        "prediction": label,
        "confidence": round(confidence, 4)
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
