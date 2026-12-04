document.addEventListener("DOMContentLoaded", function () {
    const formulario = document.querySelector(".panel-hidratacion form");

    if (!formulario) return;

    formulario.addEventListener("submit", function (evento) {
        const cantidad = formulario.querySelector("select");

        if (!cantidad || !cantidad.value) {
            evento.preventDefault();
            alert("Selecciona una cantidad de agua.");
        }
    });
});