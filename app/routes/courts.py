from flask import Blueprint, render_template, request, redirect, url_for, flash, session
from database import get_db

courts = Blueprint("courts", __name__)


@courts.route("/reservaciones", methods=["GET", "POST"])
def reservaciones():
    if "usuario_id" not in session:
        return redirect(url_for("auth.login"))

    uid = session["usuario_id"]

    if request.method == "POST":
        nombre = request.form.get("nombre", "").strip()
        area = request.form.get("area", "").strip()
        deporte = request.form.get("deporte", "").strip()
        fecha = request.form.get("fecha", "")
        hora = request.form.get("hora", "")

        if not all([nombre, area, deporte, fecha, hora]):
            flash("Completa todos los campos de la reservación.", "error")
            return redirect(url_for("courts.reservaciones"))

        db = get_db()
        db.execute(
            """INSERT INTO reservations
            (user_id, nombre, area, deporte, fecha, hora)
            VALUES (?, ?, ?, ?, ?, ?)""",
            (uid, nombre, area, deporte, fecha, hora)
        )
        db.commit()
        db.close()

        flash("Solicitud enviada. Tu reservación está pendiente de confirmación.", "success")
        return redirect(url_for("courts.reservaciones"))

    db = get_db()
    lista = db.execute(
        """SELECT * FROM reservations
        WHERE user_id = ? ORDER BY fecha DESC, hora DESC""",
        (uid,)
    ).fetchall()
    db.close()

    return render_template("reservaciones.html", reservaciones=lista)