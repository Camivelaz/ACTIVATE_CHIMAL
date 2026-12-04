document.addEventListener("DOMContentLoaded", function () {
    const indicadores = document.querySelectorAll(".indicador");

    indicadores.forEach(function (indicador, indice) {
        indicador.style.animationDelay = `${indice * 0.08}s`;
    });
});