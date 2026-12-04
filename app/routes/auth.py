from flask import Blueprint, render_template, request, redirect, url_for, flash, session
from werkzeug.security import generate_password_hash, check_password_hash
from database import get_db

auth = Blueprint("auth", __name__)


@auth.route("/registro", methods=["GET", "POST"])
def registro():
    if request.method == "POST":
        nombre = request.form.get("nombre", "").strip()
        correo = request.form.get("correo", "").strip().lower()
        password = request.form.get("password", "")

        if not nombre or not correo or not password:
            flash("Completa todos los campos.", "error")
            return redirect(url_for("auth.registro"))

        if len(password) < 6:
            flash("La contraseña debe tener al menos 6 caracteres.", "error")
            return redirect(url_for("auth.registro"))

        db = get_db()

        try:
            db.execute(
                "INSERT INTO users (nombre, correo, password) VALUES (?, ?, ?)",
                (nombre, correo, generate_password_hash(password))
            )
            db.commit()
            flash("Tu cuenta se creó correctamente. Ya puedes iniciar sesión.", "success")
            return redirect(url_for("auth.login"))
        except Exception:
            flash("Ese correo ya está registrado.", "error")
        finally:
            db.close()

    return render_template("registro.html")


@auth.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        correo = request.form.get("correo", "").strip().lower()
        password = request.form.get("password", "")

        db = get_db()
        user = db.execute(
            "SELECT * FROM users WHERE correo = ?", (correo,)
        ).fetchone()
        db.close()

        if user and check_password_hash(user["password"], password):
            session["usuario_id"] = user["id"]
            session["usuario_nombre"] = user["nombre"]
            flash("¡Bienvenido a Actívate + Chimal!", "success")
            return redirect(url_for("main.dashboard"))

        flash("Correo o contraseña incorrectos.", "error")

    return render_template("login.html")


@auth.route("/logout")
def logout():
    session.clear()
    flash("Has cerrado sesión.", "success")
    return redirect(url_for("main.inicio"))