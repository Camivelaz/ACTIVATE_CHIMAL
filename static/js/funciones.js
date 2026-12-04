document.addEventListener("DOMContentLoaded", function () {
    // Ocultar automáticamente los mensajes después de unos segundos.
    const mensajes = document.querySelectorAll(".mensaje");

    mensajes.forEach(function (mensaje) {
        setTimeout(function () {
            mensaje.style.opacity = "0";
            mensaje.style.transition = "opacity .5s";

            setTimeout(function () {
                mensaje.remove();
            }, 500);
        }, 4500);
    });
});