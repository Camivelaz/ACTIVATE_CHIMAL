from flask import Blueprint, render_template, request, redirect, url_for, flash, session
from database import get_db

reminders = Blueprint("reminders", __name__)


@reminders.route("/recordatorios", methods=["GET", "POST"])
def index():
    if "usuario_id" not in session:
        return redirect(url_for("auth.login"))

    uid = session["usuario_id"]

    if request.method == "POST":
        titulo = request.form.get("titulo", "").strip()
        descripcion = request.form.get("descripcion", "").strip()
        fecha = request.form.get("fecha", "")
        hora = request.form.get("hora", "")

        if titulo and fecha:
            db = get_db()
            db.execute(
                """INSERT INTO reminders
                (user_id, titulo, descripcion, fecha, hora)
                VALUES (?, ?, ?, ?, ?)""",
                (uid, titulo, descripcion, fecha, hora)
            )
            db.commit()
            db.close()
            flash("Recordatorio guardado.", "success")
        else:
            flash("Escribe un título y una fecha.", "error")

        return redirect(url_for("reminders.index"))

    db = get_db()
    lista = db.execute(
        "SELECT * FROM reminders WHERE user_id = ? ORDER BY fecha, hora",
        (uid,)
    ).fetchall()
    db.close()

    return render_template("recordatorios.html", recordatorios=lista)


@reminders.route("/recordatorios/completar/<int:id>", methods=["POST"])
def complete(id):
    if "usuario_id" not in session:
        return redirect(url_for("auth.login"))

    db = get_db()
    db.execute(
        "UPDATE reminders SET completado = 1 WHERE id = ? AND user_id = ?",
        (id, session["usuario_id"])
    )
    db.commit()
    db.close()

    return redirect(url_for("reminders.index"))


@reminders.route("/recordatorios/eliminar/<int:id>", methods=["POST"])
def delete(id):
    if "usuario_id" not in session:
        return redirect(url_for("auth.login"))

    db = get_db()
    db.execute(
        "DELETE FROM reminders WHERE id = ? AND user_id = ?",
        (id, session["usuario_id"])
    )
    db.commit()
    db.close()

    flash("Recordatorio eliminado.", "success")
    return redirect(url_for("reminders.index"))