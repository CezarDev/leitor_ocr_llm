# 🔧 Solução: Erro do Tesseract

## ❌ Erro que você está vendo:

```
Erro ao processar documento: Erro ao extrair texto: tesseract is not installed or it's not in your PATH
```

## ✅ Solução Rápida (3 passos)

### Passo 1: Verificar se o Tesseract está instalado

Execute o script de verificação:

```bash
cd backend
python check_tesseract.py
```

Este script vai te mostrar:
- Se o Tesseract está no PATH
- Se está em caminhos comuns do Windows
- Como configurar

### Passo 2: Instalar o Tesseract (se não estiver instalado)

**Windows:**
1. Baixe: https://github.com/UB-Mannheim/tesseract/wiki
2. Execute o instalador
3. **IMPORTANTE:** Anote o caminho de instalação (geralmente: `C:\Program Files\Tesseract-OCR\tesseract.exe`)

### Passo 3: Configurar o caminho

**Opção A: Via arquivo .env (Recomendado)**

1. Abra o arquivo `backend/.env` (ou crie copiando de `env.example`)
2. Adicione/descomente a linha:
   ```env
   TESSERACT_CMD=C:\Program Files\Tesseract-OCR\tesseract.exe
   ```
3. Ajuste o caminho se necessário
4. Reinicie o servidor backend

**Opção B: Adicionar ao PATH do Windows**

1. Abra "Variáveis de Ambiente" do Windows
2. Adicione ao PATH: `C:\Program Files\Tesseract-OCR`
3. Reinicie o terminal e o servidor

## 🧪 Testar

Depois de configurar, teste novamente:

```bash
cd backend
python check_tesseract.py
```

Deve mostrar: `✅ Tesseract está configurado corretamente!`

## 🚀 Próximos Passos

Depois que o Tesseract estiver funcionando:

1. Reinicie o servidor backend
2. Tente processar um documento novamente
3. Deve funcionar! 🎉

## ❓ Ainda com problemas?

- Verifique se o caminho está correto (use `check_tesseract.py`)
- Certifique-se de que reiniciou o servidor após configurar
- Verifique se o arquivo `.env` está na pasta `backend/`

