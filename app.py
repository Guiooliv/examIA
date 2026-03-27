import os
import logging
from flask import Flask, render_template, request, jsonify
from dotenv import load_dotenv
from google import genai
from werkzeug.utils import secure_filename

load_dotenv()

app = Flask(__name__)
logging.basicConfig(level=logging.INFO)

api_key = os.getenv("GOOGLE_API_KEY")

if not api_key:
    raise ValueError("API não configurada. Defina GOOGLE_API_KEY no .env")

client = genai.Client(api_key=api_key)

ALLOWED_EXTENSIONS = {"pdf", "png", "jpg", "jpeg", "webp"}
ALLOWED_MIME_TYPES = {
    "application/pdf",
    "image/png",
    "image/jpeg",
    "image/webp",
}
MAX_FILE_SIZE_BYTES = 5 * 1024 * 1024  # 5 MB


def montar_prompt(exame_texto: str) -> str:
    return f"""
Você é um assistente que ajuda pacientes a entender exames laboratoriais.

Regras:
- Explique em linguagem simples.
- Destaque valores alterados.
- Não feche diagnóstico.
- Seja claro, objetivo e empático.
- Sempre diga que a resposta não substitui um médico.

Exame:
{exame_texto}
"""


def arquivo_permitido(nome_arquivo: str) -> bool:
    if "." not in nome_arquivo:
        return False
    extensao = nome_arquivo.rsplit(".", 1)[1].lower()
    return extensao in ALLOWED_EXTENSIONS



def validar_arquivo(arquivo):
    nome_arquivo = secure_filename(arquivo.filename or "")
    mime_type = (arquivo.mimetype or arquivo.content_type or "").lower()

    if not nome_arquivo:
        return None, "Arquivo inválido."

    if not arquivo_permitido(nome_arquivo):
        return None, "Formato não suportado. Envie PDF, PNG, JPG, JPEG ou WEBP."

    if mime_type not in ALLOWED_MIME_TYPES:
        return None, "Tipo de arquivo não permitido. Envie PDF ou imagem válida."

    file_bytes = arquivo.read()
    if not file_bytes:
        return None, "O arquivo enviado está vazio."

    if len(file_bytes) > MAX_FILE_SIZE_BYTES:
        return None, "O arquivo excede o limite de 5 MB."

    return {
        "nome": nome_arquivo,
        "mime_type": mime_type,
        "file_bytes": file_bytes,
    }, None



def extrair_texto_resposta(response) -> str:
    if response is None:
        return ""

    texto = getattr(response, "text", None)
    if texto and texto.strip():
        return texto.strip()

    candidates = getattr(response, "candidates", None) or []
    partes_texto = []

    for candidate in candidates:
        content = getattr(candidate, "content", None)
        parts = getattr(content, "parts", None) or []
        for part in parts:
            part_text = getattr(part, "text", None)
            if part_text and part_text.strip():
                partes_texto.append(part_text.strip())

    return "\n".join(partes_texto).strip()


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/interpretar", methods=["POST"])
def interpretar():
    try:
        exame_texto = request.form.get("exame", "").strip()
        arquivo = request.files.get("file")

        if not exame_texto and not arquivo:
            return jsonify({"erro": "Nenhum dado enviado."}), 400

        conteudo_para_gemini = [montar_prompt(exame_texto)]

        if arquivo:
            arquivo_validado, erro_validacao = validar_arquivo(arquivo)
            if erro_validacao:
                return jsonify({"erro": erro_validacao}), 400

            app.logger.info(
                "Arquivo recebido: %s (%s, %d bytes)",
                arquivo_validado["nome"],
                arquivo_validado["mime_type"],
                len(arquivo_validado["file_bytes"]),
            )

            conteudo_para_gemini.append({
                "inline_data": {
                    "mime_type": arquivo_validado["mime_type"],
                    "data": arquivo_validado["file_bytes"],
                }
            })

        modelo_principal = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")
        modelos_fallback_str = os.getenv("GEMINI_MODELOS_FALLBACK", "")
        modelos_fallback = [m.strip() for m in modelos_fallback_str.split(",") if m.strip()]
        modelos_para_testar = [modelo_principal] + modelos_fallback

        response = None
        erro_final = None

        for modelo in modelos_para_testar:
            try:
                app.logger.info("Tentando analisar com o modelo: %s", modelo)
                response = client.models.generate_content(
                    model=modelo,
                    contents=conteudo_para_gemini,
                )
                app.logger.info("Sucesso com o modelo: %s", modelo)
                break
            except Exception as e:
                app.logger.warning("Falha no modelo %s: %s", modelo, e)
                erro_final = str(e)
                continue

        if not response:
            return jsonify({"erro": f"Serviço indisponível no momento. Detalhe: {erro_final}"}), 500

        texto_resposta = extrair_texto_resposta(response)
        if not texto_resposta:
            return jsonify({
                "erro": "A IA não retornou um conteúdo válido para este exame. Tente novamente com outro arquivo ou mais contexto."
            }), 502

        return jsonify({"resultado": texto_resposta})

    except Exception as e:
        app.logger.exception("Erro interno ao interpretar exame")
        return jsonify({"erro": f"Erro interno: {str(e)}"}), 500


if __name__ == "__main__":
    app.run(debug=True)
