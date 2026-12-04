from flask import Blueprint, render_template, redirect, url_for, session, request, flash
from database import get_db
from datetime import date

main = Blueprint("main", __name__)


def usuario_actual():
    if "usuario_id" not in session:
        return None

    db = get_db()
    usuario = db.execute(
        "SELECT * FROM users WHERE id = ?",
        (session["usuario_id"],)
    ).fetchone()
    db.close()

    return usuario


def requiere_login():
    if "usuario_id" not in session:
        flash("Inicia sesión para entrar a este apartado.", "info")
        return redirect(url_for("auth.login"))

    return None


@main.route("/")
def inicio():
    return render_template("inicio.html")


@main.route("/panel")
def dashboard():
    acceso = requiere_login()
    if acceso:
        return acceso

    db = get_db()
    uid = session["usuario_id"]
    hoy = date.today().isoformat()

    user = db.execute(
        "SELECT * FROM users WHERE id = ?", (uid,)
    ).fetchone()

    total = db.execute(
        "SELECT COUNT(*) AS cantidad FROM activities WHERE user_id = ?",
        (uid,)
    ).fetchone()["cantidad"]

    minutos = db.execute(
        "SELECT COALESCE(SUM(minutos), 0) AS total FROM activities WHERE user_id = ?",
        (uid,)
    ).fetchone()["total"]

    agua = db.execute(
        "SELECT COALESCE(SUM(ml), 0) AS total FROM water WHERE user_id = ? AND fecha = ?",
        (uid, hoy)
    ).fetchone()["total"]

    pasos = db.execute(
        "SELECT cantidad FROM steps WHERE user_id = ? AND fecha = ?",
        (uid, hoy)
    ).fetchone()

    recientes = db.execute(
        "SELECT * FROM activities WHERE user_id = ? ORDER BY id DESC LIMIT 5",
        (uid,)
    ).fetchall()

    db.close()

    return render_template(
        "dashboard.html",
        user=user,
        total=total,
        minutos=minutos,
        agua=agua,
        pasos=pasos["cantidad"] if pasos else 0,
        recientes=recientes
    )


@main.route("/retos")
def retos():
    return render_template("retos.html")


@main.route("/estadisticas")
def estadisticas():
    acceso = requiere_login()
    if acceso:
        return acceso

    db = get_db()
    uid = session["usuario_id"]

    total = db.execute(
        "SELECT COUNT(*) AS cantidad FROM activities WHERE user_id = ?",
        (uid,)
    ).fetchone()["cantidad"]

    minutos = db.execute(
        "SELECT COALESCE(SUM(minutos), 0) AS total FROM activities WHERE user_id = ?",
        (uid,)
    ).fetchone()["total"]

    actividades = db.execute(
        "SELECT deporte, SUM(minutos) AS minutos FROM activities "
        "WHERE user_id = ? GROUP BY deporte",
        (uid,)
    ).fetchall()

    db.close()

    return render_template(
        "estadisticas.html",
        total=total,
        minutos=minutos,
        actividades=actividades
    )


@main.route("/historial")
def historial():
    acceso = requiere_login()
    if acceso:
        return acceso

    db = get_db()
    actividades = db.execute(
        "SELECT * FROM activities WHERE user_id = ? ORDER BY fecha DESC, id DESC",
        (session["usuario_id"],)
    ).fetchall()
    db.close()

    return render_template("historial.html", actividades=actividades)


@main.route("/comunidad")
def comunidad():
    db = get_db()

    noticias = db.execute(
        "SELECT * FROM news ORDER BY id DESC"
    ).fetchall()

    eventos = db.execute(
        "SELECT * FROM events ORDER BY fecha ASC"
    ).fetchall()

    db.close()

    return render_template(
        "comunidad.html",
        noticias=noticias,
        eventos=eventos
    )


@main.route("/clasificacion")
def clasificacion():
    db = get_db()

    usuarios = db.execute("""
        SELECT users.nombre,
               COALESCE(SUM(activities.minutos), 0) AS minutos
        FROM users
        LEFT JOIN activities ON users.id = activities.user_id
        GROUP BY users.id
        ORDER BY minutos DESC
    """).fetchall()

    db.close()

    return render_template("clasificacion.html", usuarios=usuarios)


@main.route("/prevencion")
def prevencion():
    return render_template("prevencion.html")


@main.route("/contacto", methods=["GET", "POST"])
def contacto():
    acceso = requiere_login()
    if acceso:
        return acceso

    if request.method == "POST":
        asunto = request.form.get("asunto", "").strip()
        mensaje = request.form.get("mensaje", "").strip()

        if not asunto or not mensaje:
            flash("Completa todos los campos.", "error")
            return redirect(url_for("main.contacto"))

        db = get_db()
        db.execute(
            "INSERT INTO messages (user_id, asunto, mensaje) VALUES (?, ?, ?)",
            (session["usuario_id"], asunto, mensaje)
        )
        db.commit()
        db.close()

        flash("Tu mensaje se envió correctamente.", "success")
        return redirect(url_for("main.contacto"))

    return render_template("contacto.html")


@main.route("/tutorial")
def tutorial():
    return render_template("tutorial.html")