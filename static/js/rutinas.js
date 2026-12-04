document.addEventListener("DOMContentLoaded", function () {
    const tarjetas = document.querySelectorAll(".deporte-card");

    tarjetas.forEach(function (tarjeta, indice) {
        tarjeta.style.animationDelay = `${indice * 0.08}s`;
    });
});