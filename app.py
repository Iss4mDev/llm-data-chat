import os
from flask import Flask, render_template, request, jsonify
from dotenv import load_dotenv
import pandas as pd
from PyPDF2 import PdfReader
from openai import OpenAI

load_dotenv()
app = Flask(__name__)
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# Store processed text in memory for this demo
data_context = ""

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/upload", methods=["POST"])
def upload():
    global data_context
    file = request.files.get("file")
    if not file:
        return jsonify({"error": "No file uploaded"}), 400
    
    filename = file.filename
    if filename.endswith(".csv"):
        df = pd.read_csv(file)
        data_context = df.to_string()
    elif filename.endswith(".pdf"):
        reader = PdfReader(file)
        data_context = "".join([page.extract_text() for page in reader.pages])
    else:
        return jsonify({"error": "Unsupported file format"}), 400
        
    return jsonify({"message": f"Processed {filename} successfully!"})

@app.route("/chat", methods=["POST"])
def chat():
    global data_context
    user_msg = request.json.get("message")
    if not data_context:
        return jsonify({"error": "Please upload a file first"}), 400
        
    response = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[
            {"role": "system", "content": "You are a helpful data assistant. Use the following context to answer questions."},
            {"role": "system", "content": f"Context: {data_context[:4000]}"},
            {"role": "user", "content": user_msg}
        ]
    )
    
    return jsonify({"reply": response.choices[0].message.content})

if __name__ == "__main__":
    app.run(debug=True)
