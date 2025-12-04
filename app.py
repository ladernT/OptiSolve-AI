import cv2
import pytesseract
from flask import Flask, request, jsonify, render_template
from googleapiclient.discovery import build
import os
import uuid

app = Flask(__name__)

UPLOAD_FOLDER = 'uploads'
if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER


def extract_text_from_image(image_path):
    try:
        image = cv2.imread(image_path)
        gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        text = pytesseract.image_to_string(gray_image)
        return text
    except Exception as e:
        return f"Error al procesar la imagen: {e}"


def search_text(api_key, cse_id, query):
    try:
        if not query.strip():
            return []
        service = build("customsearch", "v1", developerKey=api_key)
        res = service.cse().list(q=query, cx=cse_id).execute()
        return res.get('items', [])
    except Exception as e:
        return f"Error al realizar la búsqueda: {e}"


@app.route('/api/process-image', methods=['POST'])
def process_image():
    if 'image' not in request.files:
        return jsonify({'error': 'No se encontró el archivo de imagen'}), 400

    file = request.files['image']
    api_key = request.form.get('api_key')
    cse_id = request.form.get('cse_id')

    if file.filename == '':
        return jsonify({'error': 'No se seleccionó ningún archivo'}), 400

    if not api_key or not cse_id:
        return jsonify({'error': 'La clave de API y el ID de CSE son obligatorios'}), 400

    if file:
        filename = str(uuid.uuid4()) + os.path.splitext(file.filename)[1]
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)

        extracted_text = extract_text_from_image(filepath)
        if "Error" in str(extracted_text):
            os.remove(filepath)
            return jsonify({'error': extracted_text}), 500

        search_results = search_text(api_key, cse_id, extracted_text)
        if "Error" in str(search_results):
            os.remove(filepath)
            return jsonify({'error': search_results}), 500

        os.remove(filepath)

        return jsonify({
            'extracted_text': extracted_text,
            'search_results': search_results
        })

    return jsonify({'error': 'Error desconocido'}), 500


@app.route('/')
def index():
    return render_template('index.html')

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0')
