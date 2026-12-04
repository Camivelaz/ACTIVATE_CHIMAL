import os
import uuid
from flask import Blueprint, render_template, request, redirect, url_for, flash, session, current_app
from werkzeug.utils import secure_filename
from database import get_db

profile = Blueprint("profile", __name__)


def usuario_actual():
    if "usuario_id" not in session:
        return None

    db = get_db()
    user = db.execute(
        "SELECT * FROM users WHERE id = ?",
        (session["usuario_id"],)
    ).fetchone()
    db.close()
    return user


@profile.route("/perfil", methods=["GET", "POST"])
def index():
    user = usuario_actual()

    if not user:
        return redirect(url_for("auth.login"))

    if request.method == "POST":
        nombre = request.form.get("nombre", "").strip()
        foto = request.files.get("foto")
        foto_nombre = user["foto"]

        if not nombre:
            flash("Escribe tu nombre.", "error")
            return redirect(url_for("profile.index"))

        if foto and foto.filename:
            extension = foto.filename.rsplit(".", 1)[-1].lower()

            if extension not in current_app.config["ALLOWED_EXTENSIONS"]:
                flash("Formato de imagen no permitido.", "error")
                return redirect(url_for("profile.index"))

            nombre_archivo = secure_filename(
                str(uuid.uuid4()) + "." + extension
            )

            carpeta = current_app.config["UPLOAD_FOLDER"]
            os.makedirs(carpeta, exist_ok=True)
            foto.save(os.path.join(carpeta, nombre_archivo))
            foto_nombre = nombre_archivo

        db = get_db()
        db.execute(
            "UPDATE users SET nombre = ?, foto = ? WHERE id = ?",
            (nombre, foto_nombre, session["usuario_id"])
        )
        db.commit()
        db.close()

        session["usuario_nombre"] = nombre
        flash("Tu perfil se actualizó correctamente.", "success")
        return redirect(url_for("profile.index"))

    return render_template("perfil.html", user=user)