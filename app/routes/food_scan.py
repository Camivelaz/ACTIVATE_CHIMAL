import requests
from flask import Blueprint, render_template, request, redirect, url_for, flash, session
from database import get_db

food_scan = Blueprint("food_scan", __name__)


@food_scan.route("/food-scan", methods=["GET", "POST"])
def index():
    if "usuario_id" not in session:
        return redirect(url_for("auth.login"))

    producto = None

    if request.method == "POST":
        codigo = request.form.get("codigo", "").strip()

        if not codigo.isdigit():
            flash("Escribe un código de barras válido.", "error")
        else:
            try:
                respuesta = requests.get(
                    f"https://world.openfoodfacts.org/api/v2/product/{codigo}.json",
                    timeout=10
                )
                datos = respuesta.json()

                if datos.get("status") == 1:
                    info = datos.get("product", {})
                    nutrimentos = info.get("nutriments", {})

                    producto = {
                        "codigo": codigo,
                        "nombre": info.get("product_name") or "Producto sin nombre",
                        "imagen": info.get("image_url", ""),
                        "marca": info.get("brands", ""),
                        "calorias": nutrimentos.get("energy-kcal_100g", 0),
                        "proteinas": nutrimentos.get("proteins_100g", 0),
                        "carbohidratos": nutrimentos.get("carbohydrates_100g", 0),
                        "grasas": nutrimentos.get("fat_100g", 0)
                    }

                    db = get_db()
                    db.execute(
                        """INSERT INTO food_scans
                        (user_id, codigo, nombre, calorias, proteinas,
                        carbohidratos, grasas)
                        VALUES (?, ?, ?, ?, ?, ?, ?)""",
                        (
                            session["usuario_id"],
                            producto["codigo"],
                            producto["nombre"],
                            producto["calorias"] or 0,
                            producto["proteinas"] or 0,
                            producto["carbohidratos"] or 0,
                            producto["grasas"] or 0
                        )
                    )
                    db.commit()
                    db.close()

                else:
                    flash("No encontramos ese producto en la base de datos.", "error")

            except requests.RequestException:
                flash("No se pudo conectar con el servicio. Intenta nuevamente.", "error")
            except ValueError:
                flash("No se pudo leer la información del producto.", "error")

    db = get_db()
    historial = db.execute(
        """SELECT * FROM food_scans
        WHERE user_id = ? ORDER BY id DESC LIMIT 10""",
        (session["usuario_id"],)
    ).fetchall()
    db.close()

    return render_template(
        "food_scan.html",
        producto=producto,
        historial=historial
    )