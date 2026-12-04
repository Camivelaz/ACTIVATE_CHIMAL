document.addEventListener("DOMContentLoaded", function () {
    const selector = document.getElementById("foto");
    const vista = document.getElementById("vistaFoto");
    const inicial = document.getElementById("fotoInicial");

    if (!selector || !vista) return;

    selector.addEventListener("change", function () {
        const archivo = selector.files[0];

        if (!archivo) return;

        if (!archivo.type.startsWith("image/")) {
            alert("Selecciona un archivo de imagen.");
            selector.value = "";
            return;
        }

        if (archivo.size > 5 * 1024 * 1024) {
            alert("La imagen no puede superar los 5 MB.");
            selector.value = "";
            return;
        }

        const lector = new FileReader();

        lector.onload = function (evento) {
            vista.src = evento.target.result;
            vista.hidden = false;

            if (inicial) {
                inicial.style.display = "none";
            }
        };

        lector.readAsDataURL(archivo);
    });
});