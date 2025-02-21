import os
import logging
from flask import Flask, render_template, request, jsonify
from model import AngiogramAnalyzer
import base64

# Configure logging
logging.basicConfig(level=logging.DEBUG)
logger = logging.getLogger(__name__)

app = Flask(__name__)
app.secret_key = os.environ.get("SESSION_SECRET", "default-secret-key")

# Initialize the AI model
analyzer = AngiogramAnalyzer()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    try:
        if 'image' not in request.files:
            return jsonify({'error': 'No image uploaded'}), 400

        image_file = request.files['image']
        if image_file.filename == '':
            return jsonify({'error': 'No selected file'}), 400

        # Read the image file
        image_data = image_file.read()
        
        # Analyze the image
        result = analyzer.analyze_image(image_data)
        
        return jsonify(result)

    except Exception as e:
        logger.error(f"Error during prediction: {str(e)}")
        return jsonify({'error': 'An error occurred during analysis'}), 500

@app.route('/health')
def health_check():
    return jsonify({'status': 'healthy'})
