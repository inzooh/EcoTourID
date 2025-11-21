from flask import Flask, render_template, jsonify
import json
import os

app = Flask(__name__)

# -------- Fungsi Membaca File JSON -------- #
def load_lokasi_json():
    file_path = os.path.join(os.getcwd(), "lokasi.json")
    with open(file_path, "r", encoding="utf-8") as file:
        data = json.load(file)
    return data


# -------- ROUTES -------- #
@app.route("/")
def home():
    data_lokasi = load_lokasi_json()
    return render_template("data_lokasi.html", lokasi=data_lokasi)


@app.route("/api/lokasi")
def api_lokasi():
    data_lokasi = load_lokasi_json()
    return jsonify(data_lokasi)


# -------- MAIN -------- #
if __name__ == "__main__":
    app.run(debug=True)
