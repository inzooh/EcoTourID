from flask import Flask, jsonify, render_template
import json
import os

app = Flask(__name__)

# Lokasi file JSON
JSON_PATH = os.path.join(os.getcwd(), "lokasi.json")

@app.route("/")
def home():
    return render_template("data_lokasi.html")

@app.route("/api/lokasi")
def read_json():
    try:
        with open(JSON_PATH, "r", encoding="utf-8") as f:
            data = json.load(f)
        return jsonify(data)
    except Exception as e:
        return jsonify({"error": str(e)})

if __name__ == "__main__":
    app.run(debug=True)
