document.addEventListener("DOMContentLoaded", function () {
    const boton = document.getElementById("abrirCamara");
    const lector = document.getElementById("lectorCodigo");
    const campo = document.getElementById("codigoBarras");
    const formulario = document.getElementById("formScanner");

    if (!boton || !lector || !campo) return;

    let flujo = null;
    let activo = false;
    let detector = null;
    let video = null;

    async function cerrarCamara() {
        activo = false;

        if (flujo) {
            flujo.getTracks().forEach(function (pista) {
                pista.stop();
            });
            flujo = null;
        }

        if (video) {
            video.srcObject = null;
            video.remove();
            video = null;
        }

        lector.hidden = true;
        boton.textContent = "Abrir cámara";
    }

    async function leerCodigo() {
        if (!activo || !video || !detector) return;

        try {
            const resultados = await detector.detect(video);

            if (resultados.length > 0) {
                campo.value = resultados[0].rawValue;
                await cerrarCamara();

                if (formulario) {
                    formulario.requestSubmit();
                }

                return;
            }
        } catch (error) {
            console.log("No se pudo leer el código.");
        }

        if (activo) {
            requestAnimationFrame(leerCodigo);
        }
    }

    boton.addEventListener("click", async function () {
        if (activo) {
            await cerrarCamara();
            return;
        }

        if (!("BarcodeDetector" in window)) {
            alert("Tu navegador no permite leer códigos con esta función. Puedes escribir el código manualmente.");
            return;
        }

        if (!navigator.mediaDevices || !navigator.mediaDevices.getUserMedia) {
            alert("No se puede acceder a la cámara desde este navegador o conexión.");
            return;
        }

        try {
            detector = new BarcodeDetector({
                formats: ["ean_13", "ean_8", "upc_a", "upc_e"]
            });

            flujo = await navigator.mediaDevices.getUserMedia({
                video: {
                    facingMode: { ideal: "environment" }
                },
                audio: false
            });

            video = document.createElement("video");
            video.srcObject = flujo;
            video.autoplay = true;
            video.playsInline = true;

            lector.innerHTML = "";
            lector.appendChild(video);
            lector.hidden = false;

            await video.play();

            activo = true;
            boton.textContent = "Cerrar cámara";

            leerCodigo();

        } catch (error) {
            await cerrarCamara();
            alert("No fue posible abrir la cámara. Revisa los permisos de tu navegador.");
        }
    });

    window.addEventListener("pagehide", function () {
        if (flujo) {
            flujo.getTracks().forEach(function (pista) {
                pista.stop();
            });
        }
    });
});