from datetime import date
from flask import Blueprint, render_template, request, redirect, url_for, flash, session
from database import get_db

activities = Blueprint("activities", __name__)


@activities.route("/actividades", methods=["GET", "POST"])
def index():
    if "usuario_id" not in session:
        return redirect(url_for("auth.login"))

    uid = session["usuario_id"]

    if request.method == "POST":
        deporte = request.form.get("deporte", "").strip()
        notas = request.form.get("notas", "").strip()
        fecha = request.form.get("fecha") or date.today().isoformat()

        try:
            minutos = int(request.form.get("minutos", 0))

            if not deporte or minutos <= 0 or minutos > 600:
                raise ValueError

            db = get_db()
            db.execute(
                """INSERT INTO activities
                (user_id, deporte, minutos, notas, fecha)
                VALUES (?, ?, ?, ?, ?)""",
                (uid, deporte, minutos, notas, fecha)
            )
            db.commit()
            db.close()
            flash("Actividad registrada.", "success")

        except ValueError:
            flash("Revisa los datos de la actividad.", "error")

        return redirect(url_for("activities.index"))

    db = get_db()
    lista = db.execute(
        "SELECT * FROM activities WHERE user_id = ? ORDER BY fecha DESC, id DESC",
        (uid,)
    ).fetchall()
    db.close()

    return render_template("actividades.html", actividades=lista)