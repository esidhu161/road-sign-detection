from flask import Flask, render_template, request
import os
from model_loader import load_model
from inference import run_inference

app = Flask(__name__)

UPLOAD_FOLDER = 'static/uploads'
RESULT_FOLDER = 'static/results'

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(RESULT_FOLDER, exist_ok=True)

model = load_model()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    file = request.files['image']

    filepath = os.path.join(UPLOAD_FOLDER, file.filename)
    result_path = os.path.join(RESULT_FOLDER, file.filename)

    file.save(filepath)

    predictions = run_inference(model, filepath, result_path)

    return render_template(
        'result.html',
        image=file.filename,
        predictions=predictions
    )

if __name__ == '__main__':
    app.run(debug=True)


    