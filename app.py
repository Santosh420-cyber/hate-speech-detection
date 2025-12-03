from flask import Flask, render_template, request
from model import predict_hate_speech

app = Flask(__name__)

@app.route('/')
def home():
    return render_template("index.html")

@app.route('/predict', methods=['POST'])
def predict():
    text = request.form['text']
    result = predict_hate_speech(text)
    return f"Prediction: {result}"

if __name__ == "__main__":
    app.run(debug=True)
