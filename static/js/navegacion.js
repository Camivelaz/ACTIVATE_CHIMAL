document.addEventListener("DOMContentLoaded", function () {
    const boton = document.getElementById("menuToggle");
    const navegacion = document.getElementById("navegacion");

    if (boton && navegacion) {
        boton.addEventListener("click", function () {
            navegacion.classList.toggle("abierto");
        });

        navegacion.querySelectorAll("a").forEach(function (enlace) {
            enlace.addEventListener("click", function () {
                navegacion.classList.remove("abierto");
            });
        });
    }

    // Evita que enlaces vacíos provoquen saltos al principio.
    document.querySelectorAll('a[href="#"]').forEach(function (enlace) {
        enlace.addEventListener("click", function (evento) {
            evento.preventDefault();
        });
    });
});