document.addEventListener("DOMContentLoaded", () => {
    const btnInterpretar = document.getElementById("submit");
    const resultado = document.getElementById("resultado");
    const status = document.getElementById("status");
    const campoTexto = document.getElementById("op1");
    const campoArquivo = document.getElementById("file");

    let enviando = false;
    const textoOriginalBotao = btnInterpretar ? btnInterpretar.textContent : "Interpretar exame";

    function definirEstadoEnvio(ativo) {
        enviando = ativo;

        if (!btnInterpretar) return;

        btnInterpretar.disabled = ativo;
        btnInterpretar.textContent = ativo ? "Analisando..." : textoOriginalBotao;
        status.innerText = ativo ? "Processando exame..." : "Aguardando...";
    }

    if (!btnInterpretar) return;

    btnInterpretar.addEventListener("click", async () => {
        if (enviando) return;

        const exameTexto = campoTexto ? campoTexto.value.trim() : "";
        const arquivo = campoArquivo && campoArquivo.files.length > 0 ? campoArquivo.files[0] : null;

        if (!exameTexto && !arquivo) {
            resultado.innerText = "Por favor, digite o exame ou envie um arquivo.";
            status.innerText = "Nenhum dado enviado.";
            return;
        }

        const formData = new FormData();
        if (exameTexto) formData.append("exame", exameTexto);
        if (arquivo) formData.append("file", arquivo);

        definirEstadoEnvio(true);
        resultado.innerText = "Analisando exame...";

        try {
            const response = await fetch("/interpretar", {
                method: "POST",
                body: formData,
            });

            const data = await response.json();

            if (!response.ok) {
                resultado.innerText = data.erro || "Erro ao interpretar o exame.";
                status.innerText = "Erro na análise.";
                return;
            }

            resultado.innerText = data.resultado || "Nenhuma resposta foi retornada.";
            status.innerText = "Análise concluída com sucesso.";
        } catch (error) {
            resultado.innerText = "Erro ao conectar com o servidor.";
            status.innerText = "Erro de conexão.";
            console.error("Erro:", error);
        } finally {
            definirEstadoEnvio(false);
        }
    });
});
