import os
from flask import Blueprint, render_template, request, redirect, url_for, flash, session
from database import get_db

admin = Blueprint("admin", __name__)


def es_administrador():
    if "usuario_id" not in session:
        return False

    correo_admin = os.environ.get("ADMIN_EMAIL", "").strip().lower()

    if not correo_admin:
        return False

    db = get_db()
    user = db.execute(
        "SELECT correo FROM users WHERE id = ?",
        (session["usuario_id"],)
    ).fetchone()
    db.close()

    return bool(user and user["correo"].lower() == correo_admin)


@admin.route("/administracion", methods=["GET", "POST"])
def index():
    if not es_administrador():
        flash("No tienes permiso para entrar a esta sección.", "error")
        return redirect(url_for("main.dashboard"))

    db = get_db()

    if request.method == "POST":
        tipo = request.form.get("tipo")

        if tipo == "evento":
            titulo = request.form.get("titulo", "").strip()
            descripcion = request.form.get("descripcion", "").strip()
            fecha = request.form.get("fecha", "")
            hora = request.form.get("hora", "")

            if titulo and fecha:
                db.execute(
                    """INSERT INTO events (titulo, descripcion, fecha, hora)
                    VALUES (?, ?, ?, ?)""",
                    (titulo, descripcion, fecha, hora)
                )
                db.commit()
                flash("Evento publicado.", "success")

        elif tipo == "noticia":
            titulo = request.form.get("titulo", "").strip()
            contenido = request.form.get("contenido", "").strip()

            if titulo and contenido:
                db.execute(
                    "INSERT INTO news (titulo, contenido) VALUES (?, ?)",
                    (titulo, contenido)
                )
                db.commit()
                flash("Noticia publicada.", "success")

        db.close()
        return redirect(url_for("admin.index"))

    eventos = db.execute(
        "SELECT * FROM events ORDER BY fecha DESC"
    ).fetchall()

    noticias = db.execute(
        "SELECT * FROM news ORDER BY id DESC"
    ).fetchall()

    reservaciones = db.execute(
        """SELECT reservations.*, users.correo
        FROM reservations
        JOIN users ON users.id = reservations.user_id
        ORDER BY reservations.id DESC"""
    ).fetchall()

    db.close()

    return render_template(
        "admin.html",
        eventos=eventos,
        noticias=noticias,
        reservaciones=reservaciones
    )