from datetime import date
from flask import Blueprint, render_template, request, redirect, url_for, flash, session
from database import get_db

steps = Blueprint("steps", __name__)


@steps.route("/pasos", methods=["GET", "POST"])
def index():
    if "usuario_id" not in session:
        return redirect(url_for("auth.login"))

    uid = session["usuario_id"]
    hoy = date.today().isoformat()

    if request.method == "POST":
        try:
            cantidad = int(request.form.get("cantidad", 0))

            if cantidad < 0 or cantidad > 100000:
                raise ValueError

            db = get_db()
            db.execute(
                """INSERT INTO steps (user_id, cantidad, fecha)
                VALUES (?, ?, ?)
                ON CONFLICT(user_id, fecha)
                DO UPDATE SET cantidad = excluded.cantidad""",
                (uid, cantidad, hoy)
            )
            db.commit()
            db.close()

            flash("Registro de pasos actualizado.", "success")

        except ValueError:
            flash("Escribe una cantidad válida.", "error")

        return redirect(url_for("steps.index"))

    db = get_db()
    registro = db.execute(
        "SELECT cantidad FROM steps WHERE user_id = ? AND fecha = ?",
        (uid, hoy)
    ).fetchone()
    db.close()

    cantidad = registro["cantidad"] if registro else 0

    return render_template("retos.html", pasos=cantidad)