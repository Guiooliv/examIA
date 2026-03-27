# 🩺 ExamIA

Aplicação web simples que utiliza Inteligência Artificial (Google Gemini) para ajudar pacientes a compreenderem seus exames laboratoriais de forma simples e acessível.

⚠️ **Aviso:** Esta ferramenta é apenas informativa e não substitui a consulta médica.

---

## 🛠️ Tecnologias Utilizadas

* **Python 3.10+**
* **Flask** - Framework web
* **Google Gemini API** - Inteligência Artificial generativa
* **HTML5 / CSS3 / JavaScript** - Frontend
* **python-dotenv** - Gerenciamento de variáveis de ambiente

---

## 📡 Rotas da API

| Método | Rota | Descrição |
| :--- | :--- | :--- |
| **GET** | `/` | Retorna a página principal (index.html) |
| **POST** | `/interpretar` | Recebe o exame e retorna a análise |

### POST `/interpretar`

**Parâmetros (form-data):**

| Campo | Tipo | Obrigatório | Descrição |
| :--- | :--- | :--- | :--- |
| `exame` | string | Não* | Texto do exame colado |
| `file` | file | Não* | Arquivo de imagem ou PDF do exame |

*\*Pelo menos um dos campos deve ser enviado.*

---

## ✨ Funcionalidades

- Entrada de exames por texto ou upload de arquivos (imagens/PDF).
- Análise automática com Google Gemini.
- Sistema de fallback com múltiplos modelos de IA.
- Interface responsiva com tema escuro.

---

## 🚀 Como Executar

### 1. Clone e acesse o projeto
```bash
git clone [https://github.com/Guiooliv/examIA.git](https://github.com/Guiooliv/examIA.git)
cd examia/backend
```

### 2. Crie um ambiente virtual e instale as dependências
```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

### 3. Configure o arquivo .env
Crie um arquivo chamado `.env` na raiz do backend e adicione:
```env
GOOGLE_API_KEY=sua_api_key_aqui
GEMINI_MODEL=gemini-2.5-flash-lite
GEMINI_MODELOS_FALLBACK=gemini-2.5-flash,gemini-3-flash-preview
```

### 4. Execute o servidor
```bash
python app.py
```
Acesse no navegador: **http://localhost:5000**

### 5. Como usar
1. Cole o texto do exame ou faça upload de uma imagem/PDF.
2. Clique em "Interpretar exame".
3. Aguarde a análise e leia o resultado.

```
Com esse arquivo salvo, você está pronto para fazer aqueles commits de documentação (`docs: adiciona README...`) e finalizar! 
```

## 📚 Objetivo do projeto

Este projeto foi desenvolvido como atividade final de curso, com foco em aplicar conceitos de:

1. integração com APIs de IA
2. desenvolvimento web com Flask
3. usabilidade e experiência do usuário
4. comunicação clara de informações técnicas para linguagem acessível

## ⚠️ Observações
* O sistema pode cometer erros de interpretação
* A resposta gerada pela IA não deve ser usada como diagnóstico
* Para decisões médicas, o usuário deve procurar um profissional de saúde
