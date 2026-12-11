from flask import Flask, jsonify

app = Flask(__name__)

VERSION = "1.0"


@app.route("/")
def index():
    return f"""<!doctype html>
<html lang="es">
<head><meta charset="utf-8"><title>Flask DevSecOps</title></head>
<body style="font-family:sans-serif;text-align:center;margin-top:10%">
  <h1>Flask DevSecOps</h1>
  <p>Alejandro Ramos Pérez - 2º ASIR</p>
  <p>Versión {VERSION}</p>
</body>
</html>"""


@app.route("/health")
def health():
    return jsonify(status="ok"), 200
