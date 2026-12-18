from flask import Flask, render_template
from datetime import datetime

app = Flask(__name__)

PRODUCTOS = [
    {"id": 1, "nombre": "Chevrolet Sail 2021", "precio": 11500, "categoria": "Sedan", "emoji": "🚗"},
    {"id": 2, "nombre": "Kia Sportage 2019", "precio": 19800, "categoria": "SUV", "emoji": "🚙"},
    {"id": 3, "nombre": "Toyota Hilux 2018", "precio": 26500, "categoria": "Camioneta", "emoji": "🛻"},
    {"id": 4, "nombre": "Hyundai Accent 2020", "precio": 13200, "categoria": "Compacto", "emoji": "🚘"}
]

@app.route("/")
def inicio():
    return render_template("inicio.html", productos=PRODUCTOS)

@app.route("/nosotros")
def nosotros():
    return render_template("nosotros.html")

@app.route("/hora")
def hora():
    return f"<h1>Son las {datetime.now():%H:%M:%S}</h1>"

if __name__ == "__main__":
    app.run(debug=True)