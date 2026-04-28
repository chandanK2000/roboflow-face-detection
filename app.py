from flask import Flask, render_template, request, jsonify
from dotenv import load_dotenv
import os
import requests
import base64

load_dotenv()

app = Flask(__name__)

# 🔐 Load from .env
API_KEY = os.getenv("ROBOFLOW_API_KEY")
MODEL_URL = os.getenv("MODEL_URL")



@app.route('/')
def home():
    return render_template('index.html')


@app.route('/predict', methods=['POST'])
def predict():
    try:
        file = request.files['image']

        # convert image to base64
        image_bytes = file.read()
        encoded_image = base64.b64encode(image_bytes).decode('utf-8')

        # call roboflow API
        response = requests.post(
            MODEL_URL,
            params={"api_key": API_KEY},
            data=encoded_image,
            headers={"Content-Type": "application/x-www-form-urlencoded"}
        )

        result = response.json()

        return jsonify(result)

    except Exception as e:
        return jsonify({"error": str(e)})


if __name__ == "__main__":
    app.run(debug=True)