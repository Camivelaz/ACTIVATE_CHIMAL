document.addEventListener("DOMContentLoaded", function () {

    const canvas = document.getElementById("snoopy-canvas");

    if (!canvas) return;

    const ctx = canvas.getContext("2d");

    const imagen = new Image();
    imagen.src = "/static/img/snoopy-deportivo.png";

    let ancho = 0;
    let alto = 0;
    let tiempo = 0;
    let imagenLista = false;

    const estrellas = [];

    function ajustarCanvas() {
        const rect = canvas.getBoundingClientRect();
        const escala = window.devicePixelRatio || 1;

        ancho = rect.width;
        alto = rect.height;

        canvas.width = ancho * escala;
        canvas.height = alto * escala;

        ctx.setTransform(escala, 0, 0, escala, 0, 0);
    }

    function crearEstrellas() {
        estrellas.length = 0;

        for (let i = 0; i < 18; i++) {
            estrellas.push({
                x: Math.random() * ancho,
                y: Math.random() * alto,
                tamano: Math.random() * 3 + 1,
                velocidad: Math.random() * 0.5 + 0.2,
                fase: Math.random() * Math.PI * 2
            });
        }
    }

    function dibujarEstrellas() {
        estrellas.forEach(function (estrella) {

            const brillo = (Math.sin(tiempo * 0.04 + estrella.fase) + 1) / 2;

            ctx.beginPath();

            ctx.arc(
                estrella.x,
                estrella.y,
                estrella.tamano * brillo,
                0,
                Math.PI * 2
            );

            ctx.fillStyle = "rgba(255,255,255," + (0.3 + brillo * 0.7) + ")";
            ctx.fill();

            estrella.y -= estrella.velocidad;

            if (estrella.y < -5) {
                estrella.y = alto + 5;
                estrella.x = Math.random() * ancho;
            }
        });
    }

    function dibujarSnoopy() {

        if (!imagenLista) {
            ctx.fillStyle = "#ffffff";
            ctx.font = "bold 17px Arial";
            ctx.textAlign = "center";
            ctx.fillText("Coloca snoopy-deportivo.png en static/img", ancho / 2, alto / 2);
            return;
        }

        const movimiento = Math.sin(tiempo * 0.035) * 10;
        const inclinacion = Math.sin(tiempo * 0.025) * 0.035;

        const maxAncho = ancho * 0.83;
        const maxAlto = alto * 0.83;

        const proporcion = Math.min(
            maxAncho / imagen.width,
            maxAlto / imagen.height
        );

        const imgAncho = imagen.width * proporcion;
        const imgAlto = imagen.height * proporcion;

        ctx.save();

        ctx.translate(ancho / 2, alto / 2 + movimiento);
        ctx.rotate(inclinacion);

        ctx.shadowColor = "rgba(0, 190, 255, 0.55)";
        ctx.shadowBlur = 28;

        ctx.drawImage(
            imagen,
            -imgAncho / 2,
            -imgAlto / 2,
            imgAncho,
            imgAlto
        );

        ctx.restore();
    }

    function animar() {

        tiempo++;

        ctx.clearRect(0, 0, ancho, alto);

        dibujarEstrellas();
        dibujarSnoopy();

        requestAnimationFrame(animar);
    }

    imagen.onload = function () {
        imagenLista = true;
    };

    imagen.onerror = function () {
        imagenLista = false;
    };

    ajustarCanvas();
    crearEstrellas();
    animar();

    window.addEventListener("resize", function () {
        ajustarCanvas();
        crearEstrellas();
    });

});