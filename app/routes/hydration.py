from datetime import date
from flask import Blueprint, render_template, request, redirect, url_for, flash, session
from database import get_db

hydration = Blueprint("hydration", __name__)


@hydration.route("/hidratacion", methods=["GET", "POST"])
def index():
    if "usuario_id" not in session:
        return redirect(url_for("auth.login"))

    uid = session["usuario_id"]
    hoy = date.today().isoformat()

    if request.method == "POST":
        try:
            ml = int(request.form.get("ml", 0))

            if ml <= 0 or ml > 2000:
                flash("Ingresa una cantidad válida.", "error")
            else:
                db = get_db()
                db.execute(
                    "INSERT INTO water (user_id, ml, fecha) VALUES (?, ?, ?)",
                    (uid, ml, hoy)
                )
                db.commit()
                db.close()
                flash("Registro de agua guardado.", "success")
        except ValueError:
            flash("Escribe una cantidad válida.", "error")

        return redirect(url_for("hydration.index"))

    db = get_db()
    registros = db.execute(
        "SELECT * FROM water WHERE user_id = ? AND fecha = ? ORDER BY id DESC",
        (uid, hoy)
    ).fetchall()

    total = sum(registro["ml"] for registro in registros)
    db.close()

    return render_template(
        "hidratacion.html",
        registros=registros,
        total=total
    )