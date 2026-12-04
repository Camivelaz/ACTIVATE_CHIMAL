document.addEventListener("DOMContentLoaded", function () {
    const fecha = document.querySelector('input[name="fecha"]');

    if (fecha) {
        const hoy = new Date();
        const anio = hoy.getFullYear();
        const mes = String(hoy.getMonth() + 1).padStart(2, "0");
        const dia = String(hoy.getDate()).padStart(2, "0");

        fecha.min = `${anio}-${mes}-${dia}`;
    }
});