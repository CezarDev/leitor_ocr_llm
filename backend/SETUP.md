# 🚀 Setup Rápido do Backend

## ⚠️ IMPORTANTE: Ambiente Virtual

**SEMPRE ative o ambiente virtual antes de executar qualquer script!**

## Passo a Passo

### 1. Criar Ambiente Virtual (se ainda não criou)

```bash
cd backend
python -m venv venv
```

### 2. Ativar Ambiente Virtual

**Windows:**
```bash
venv\Scripts\activate
```

**Linux/Mac:**
```bash
source venv/bin/activate
```

✅ **Você saberá que está ativado quando ver `(venv)` no início da linha do terminal**

### 3. Instalar Dependências

```bash
pip install -r requirements.txt
```

### 4. Configurar Variáveis de Ambiente

```bash
# Windows
copy env.example .env

# Linux/Mac
cp env.example .env
```

Edite o arquivo `.env` se necessário.

### 5. Verificar Instalação

```bash
python check_all.py
```

## 🔍 Verificar se o Ambiente Virtual Está Ativo

Se você ver `(venv)` no início da linha do terminal, está ativo!

**Exemplo:**
```
(venv) PS C:\Users\...\backend> 
```

## ❌ Erro: "No module named 'dotenv'" ou similar

**Causa:** Ambiente virtual não está ativado ou dependências não estão instaladas.

**Solução:**
1. Ative o ambiente virtual (passo 2 acima)
2. Instale as dependências (passo 3 acima)
3. Tente novamente

## 🎯 Comandos Rápidos

```bash
# Ativar venv (Windows)
venv\Scripts\activate

# Ativar venv (Linux/Mac)
source venv/bin/activate

# Instalar dependências
pip install -r requirements.txt

# Verificar tudo
python check_all.py

# Iniciar servidor
python main.py
```

## 💡 Dica

Crie um alias ou script para facilitar:

**Windows (start.bat):**
```batch
@echo off
call venv\Scripts\activate
python main.py
```

**Linux/Mac (start.sh):**
```bash
#!/bin/bash
source venv/bin/activate
python main.py
```

