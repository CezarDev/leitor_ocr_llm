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

## ✅ Verificar Instalação

Antes de testar, verifique se tudo está OK:

```bash
cd backend

# IMPORTANTE: Ative o ambiente virtual primeiro!
venv\Scripts\activate  # Windows
# ou
source venv/bin/activate  # Linux/Mac

# Agora execute a verificação
python check_all.py
```

Este script verifica Tesseract e Ollama de uma vez!

⚠️ **Se aparecer erro de módulos não encontrados**, certifique-se que:
1. O ambiente virtual está ativado
2. As dependências estão instaladas: `pip install -r requirements.txt`

## ✅ Testar

1. Tire uma foto ou use uma imagem de nota fiscal/boleto
2. Faça upload no site
3. Clique em "Processar Documento"
4. Veja os resultados!

## 🐛 Problemas Comuns

**Tesseract não encontrado:**

1. Execute o script de verificação:
   ```bash
   cd backend
   python check_tesseract.py
   ```

2. Configure no arquivo `backend/.env`:
   ```env
   TESSERACT_CMD=C:\Program Files\Tesseract-OCR\tesseract.exe
   ```

3. Reinicie o servidor

📖 **Guia completo:** Veja [SOLUCAO_TESSERACT.md](./SOLUCAO_TESSERACT.md)

**Ollama não conecta:**

1. Execute o script de verificação:
   ```bash
   cd backend
   python check_ollama.py
   ```

2. Inicie o servidor Ollama (em terminal separado):
   ```bash
   ollama serve
   ```

3. Verifique se o modelo está instalado:
   ```bash
   ollama pull llama2
   ```

📖 **Guia completo:** Veja [SOLUCAO_OLLAMA.md](./SOLUCAO_OLLAMA.md)

**Erro de CORS:**
- Verifique se o frontend está em `http://localhost:3000`
- Ou ajuste CORS no `backend/main.py`

