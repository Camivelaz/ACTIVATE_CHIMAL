from flask import Blueprint, render_template

sports = Blueprint("sports", __name__)

deportes = [
    {
        "nombre": "Fútbol",
        "icono": "⚽",
        "descripcion": "Trabajo en equipo, coordinación y resistencia."
    },
    {
        "nombre": "Básquetbol",
        "icono": "🏀",
        "descripcion": "Agilidad, precisión y colaboración."
    },
    {
        "nombre": "Voleibol",
        "icono": "🏐",
        "descripcion": "Comunicación, reflejos y coordinación."
    },
    {
        "nombre": "Atletismo",
        "icono": "🏃",
        "descripcion": "Movimiento, velocidad y resistencia."
    },
    {
        "nombre": "Ciclismo",
        "icono": "🚴",
        "descripcion": "Equilibrio y actividad al aire libre."
    },
    {
        "nombre": "Entrenamiento funcional",
        "icono": "💪",
        "descripcion": "Ejercicios variados para desarrollar habilidades."
    }
]


@sports.route("/deportes")
def index():
    return render_template("deportes.html", deportes=deportes)


@sports.route("/rutinas")
def rutinas():
    return render_template("rutinas.html", deportes=deportes)