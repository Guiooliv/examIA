const botao = document.getElementById("submit");
const textarea = document.getElementById("op1");
const fileInput = document.getElementById("files");
const statusDiv = document.getElementById("status");
const resultadoDiv = document.getElementById("resultado");

botao.addEventListener("click", async () => {
    const exameTexto = textarea.value.trim();
    const arquivo = fileInput.files[0];

    if (!exameTexto && !arquivo) {
        statusDiv.textContent = "Por favor, cole o texto ou selecione um arquivo.";
        return;
    }

    statusDiv.innerHTML = `Analisando<span class="dot"> .</span><span class="dot"> .</span><span class="dot"> .</span>`;
    resultadoDiv.textContent = "";


    const formData = new FormData();
    formData.append("exame", exameTexto);
    if (arquivo) {
        formData.append("file", arquivo);
    }

    try {
        const response = await fetch("/interpretar", {
            method: "POST",
            body: formData
        });

        const data = await response.json();

        if (!response.ok) throw new Error(data.erro || "Erro na requisição.");

        statusDiv.textContent = "Concluído.";
        resultadoDiv.textContent = data.resultado;
    } catch (error) {
        statusDiv.textContent = "Erro ao interpretar.";
        resultadoDiv.textContent = error.message;
    }
});
