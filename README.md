# 🩺 ExamIA

Aplicação web simples que utiliza Inteligência Artificial (Google Gemini) para ajudar pacientes a compreenderem seus exames laboratoriais de forma simples e acessível.

> ⚠️ **Aviso:** Esta ferramenta é apenas informativa e não substitui a consulta médica.

## 🛠️ Tecnologias Utilizadas

- **Python 3.10+**
- **Flask** - Framework web
- **Google Gemini API** - Inteligência Artificial generativa
- **HTML5 / CSS3 / JavaScript** - Frontend
- **python-dotenv** - Gerenciamento de variáveis de ambiente


## 📡 Rotas da API

| Método | Rota           | Descrição                              |
|--------|----------------|----------------------------------------|
| GET    | `/`            | Retorna a página principal (index.html)|
| POST   | `/interpretar` | Recebe o exame e retorna a análise     |


### POST `/interpretar`

**Parâmetros (form-data):**
| Campo  | Tipo   | Obrigatório | Descrição                          |
|--------|--------|-------------|------------------------------------|
| exame  | string | Não*        | Texto do exame colado              |
| file   | file   | Não*        | Arquivo de imagem ou PDF do exame  |

> *Pelo menos um dos campos deve ser enviado.


## ✨ Funcionalidades

- Entrada de exames por texto ou upload de arquivos (imagens/PDF)
- Análise automática com Google Gemini
- Sistema de fallback com múltiplos modelos de IA
- Interface responsiva com tema escuro

## 🚀 Como Executar

### 1. Clone e acesse o projeto

```bash
git clone https://github.com/Guiooliv/examIA.git
cd examia/backend
```

### 2. Crie um ambiente virtual e instale as dependências
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt

### 3. Configure o arquivo .env
GOOGLE_API_KEY=sua_api_key_aqui
GEMINI_MODEL=gemini-2.5-flash-lite
GEMINI_MODELOS_FALLBACK=gemini-2.5-flash,gemini-3-flash-preview

### 4. Execute e rode o servidor
python app.py
Acesse: http://localhost:5000

### 5. Como usar
Cole o texto do exame ou faça upload de uma imagem/PDF
Clique em "Interpretar exame"
Aguarde a análise e leia o resultado
