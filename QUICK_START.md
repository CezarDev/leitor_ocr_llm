# 🚀 Guia Rápido de Início

## Setup Rápido (5 minutos)

### 1. Instalar Tesseract OCR

**Windows:**
- Baixe: https://github.com/UB-Mannheim/tesseract/wiki
- Instale e anote o caminho (geralmente: `C:\Program Files\Tesseract-OCR\tesseract.exe`)

**Linux:**
```bash
sudo apt-get install tesseract-ocr tesseract-ocr-por
```

**Mac:**
```bash
brew install tesseract tesseract-lang
```

### 2. Instalar Ollama (para LLM local)

- Baixe: https://ollama.ai
- Instale e execute
- Baixe um modelo:
```bash
ollama pull llama2
```

### 3. Configurar Backend

```bash
cd backend
python -m venv venv

# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate

pip install -r requirements.txt
copy env.example .env  # Windows
# ou
cp env.example .env    # Linux/Mac
```

### 4. Configurar Frontend

```bash
cd frontend
npm install
```

### 5. Executar

**Terminal 1 - Backend:**
```bash
cd backend
python main.py
```

**Terminal 2 - Frontend:**
```bash
cd frontend
npm run dev
```

### 6. Acessar

Abra: http://localhost:3000

## ✅ Testar

1. Tire uma foto ou use uma imagem de nota fiscal/boleto
2. Faça upload no site
3. Clique em "Processar Documento"
4. Veja os resultados!

## 🐛 Problemas Comuns

**Tesseract não encontrado:**
- Edite `backend/services/ocr_service.py`
- Descomente e ajuste o caminho do Tesseract

**Ollama não conecta:**
- Certifique-se que Ollama está rodando
- Execute: `ollama serve`

**Erro de CORS:**
- Verifique se o frontend está em `http://localhost:3000`
- Ou ajuste CORS no `backend/main.py`

