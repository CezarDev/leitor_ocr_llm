# 📄 Leitor Inteligente de Notas Fiscais e Boletos

Projeto completo de OCR + LLM para processamento inteligente de documentos fiscais e financeiros.

## 🎯 O que este projeto faz?

Este projeto combina **OCR (Tesseract)** e **LLM (Large Language Model)** para:

- ✅ **Extrair texto** de imagens de notas fiscais e boletos usando OCR
- ✅ **Processar e estruturar** dados automaticamente usando LLM
- ✅ **Identificar campos** importantes (valores, datas, CNPJs, etc.)
- ✅ **Classificar documentos** (Nota Fiscal vs Boleto)
- ✅ **Gerar resumos** e insights dos documentos
- ✅ **Interface web moderna** para upload e visualização

## 🚀 Tecnologias

### Backend
- **Python 3.10+** com FastAPI
- **Tesseract OCR** para extração de texto
- **LLM**: Ollama (local) ou OpenAI API
- **Pillow** para processamento de imagens

### Frontend
- **React 18** com Vite
- **Axios** para requisições HTTP
- Interface moderna e responsiva

## 📦 Instalação

### Pré-requisitos

1. **Python 3.10+**
2. **Node.js 18+**
3. **Tesseract OCR**

#### Instalar Tesseract

**Windows:**
```bash
# Baixar e instalar de: https://github.com/UB-Mannheim/tesseract/wiki
# Ou via chocolatey:
choco install tesseract
```

**Linux (Ubuntu/Debian):**
```bash
sudo apt-get install tesseract-ocr
sudo apt-get install tesseract-ocr-por  # Português
```

**macOS:**
```bash
brew install tesseract
brew install tesseract-lang  # Idiomas
```

### Backend

```bash
cd backend

# Criar ambiente virtual
python -m venv venv

# Ativar (Windows)
venv\Scripts\activate

# Ativar (Linux/Mac)
source venv/bin/activate

# Instalar dependências
pip install -r requirements.txt

# Copiar arquivo de configuração
copy .env.example .env  # Windows
cp .env.example .env    # Linux/Mac

# Editar .env se necessário
```

### Frontend

```bash
cd frontend

# Instalar dependências
npm install
```

## 🔧 Configuração

### LLM - Opção 1: Ollama (Recomendado - Gratuito e Local)

1. **Instalar Ollama**: https://ollama.ai
2. **Baixar modelo**:
```bash
ollama pull llama2
# ou
ollama pull mistral
```

3. **Configurar `.env`**:
```env
LLM_PROVIDER=ollama
LLM_MODEL=llama2
OLLAMA_BASE_URL=http://localhost:11434
```

### LLM - Opção 2: OpenAI API

1. Obter API key em: https://platform.openai.com
2. **Configurar `.env`**:
```env
LLM_PROVIDER=openai
OPENAI_API_KEY=sk-your-key-here
```

## 🏃 Executando

### 1. Iniciar Backend

```bash
cd backend
python main.py
# ou
uvicorn main:app --reload
```

Backend estará em: http://localhost:8000

### 2. Iniciar Frontend

```bash
cd frontend
npm run dev
```

Frontend estará em: http://localhost:3000

### 3. Usar a aplicação

1. Acesse http://localhost:3000
2. Faça upload de uma imagem de nota fiscal ou boleto
3. Clique em "Processar Documento"
4. Veja os resultados estruturados!

## 📁 Estrutura do Projeto

```
leitor_ocr_llm/
├── backend/
│   ├── main.py                 # API FastAPI
│   ├── services/
│   │   ├── ocr_service.py      # Serviço OCR
│   │   ├── llm_service.py      # Serviço LLM
│   │   └── document_processor.py # Processador principal
│   ├── requirements.txt
│   └── .env.example
├── frontend/
│   ├── src/
│   │   ├── App.jsx             # Componente principal
│   │   ├── App.css
│   │   └── main.jsx
│   ├── package.json
│   └── vite.config.js
└── README.md
```

## 🎨 Funcionalidades

### ✅ Implementadas

- [x] Upload de imagens
- [x] Extração de texto com OCR
- [x] Processamento com LLM
- [x] Identificação automática de tipo de documento
- [x] Estruturação de dados
- [x] Interface web moderna
- [x] Suporte a múltiplos LLMs (Ollama/OpenAI)

### 🚧 Melhorias Futuras

- [ ] Armazenamento de documentos (MinIO/S3)
- [ ] Histórico de processamentos
- [ ] Exportação para PDF/Excel
- [ ] Processamento em lote melhorado
- [ ] Validação de CNPJ/CPF
- [ ] Dashboard com estatísticas
- [ ] API de busca e filtros

## 🔍 Exemplos de Uso

### API Direta

```bash
curl -X POST "http://localhost:8000/api/process" \
  -H "Content-Type: multipart/form-data" \
  -F "file=@nota_fiscal.jpg"
```

### Processamento em Lote

```bash
curl -X POST "http://localhost:8000/api/process-batch" \
  -H "Content-Type: multipart/form-data" \
  -F "files=@doc1.jpg" \
  -F "files=@doc2.jpg"
```

## 🧪 Verificação Rápida

Para verificar se tudo está configurado corretamente:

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

## 🐛 Troubleshooting

### Erro: Tesseract não encontrado

**Solução rápida:**

1. **Execute o script de verificação:**
   ```bash
   cd backend
   python check_tesseract.py
   ```

2. **Configure no arquivo `.env`:**
   ```env
   TESSERACT_CMD=C:\Program Files\Tesseract-OCR\tesseract.exe
   ```
   (Ajuste o caminho conforme sua instalação)

3. **Reinicie o servidor backend**

📖 **Guia completo:** Veja [SOLUCAO_TESSERACT.md](./SOLUCAO_TESSERACT.md)

### Erro: Ollama não conecta

**Solução rápida:**

1. **Execute o script de verificação:**
   ```bash
   cd backend
   python check_ollama.py
   ```

2. **Inicie o servidor Ollama** (em um terminal separado):
   ```bash
   ollama serve
   ```

3. **Verifique se o modelo está instalado:**
   ```bash
   ollama list
   ollama pull llama2  # Se não estiver instalado
   ```

4. **Reinicie o servidor backend**

📖 **Guia completo:** Veja [SOLUCAO_OLLAMA.md](./SOLUCAO_OLLAMA.md)

### Baixa qualidade de OCR

- Use imagens de alta resolução
- Garanta boa iluminação e contraste
- Tente pré-processar a imagem (ajustar brilho/contraste)

## 📝 Licença

Este projeto é para fins educacionais e portfólio.

## 🤝 Contribuindo

Sinta-se à vontade para fazer fork e melhorar o projeto!

---

**Desenvolvido com ❤️ usando OCR + LLM**

