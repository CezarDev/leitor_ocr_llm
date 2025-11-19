# 🔧 Solução: Erro do Ollama

## ❌ Erro que você está vendo:

```json
{
  "error": "",
  "fallback": "Usando processamento básico"
}
```

Ou outros erros relacionados ao Ollama.

## ✅ Solução Rápida (3 passos)

### Passo 1: Verificar se o Ollama está instalado

Execute o script de verificação:

```bash
cd backend
python check_ollama.py
```

Este script vai te mostrar:
- Se o Ollama está instalado
- Se o servidor está rodando
- Se o modelo está disponível
- Como resolver problemas

### Passo 2: Iniciar o servidor Ollama

O Ollama precisa estar rodando como servidor. Abra um **novo terminal** e execute:

```bash
ollama serve
```

**IMPORTANTE:** Deixe este terminal aberto enquanto usar o projeto!

### Passo 3: Verificar se o modelo está instalado

Verifique se o modelo configurado está disponível:

```bash
ollama list
```

Se o modelo não estiver listado, baixe-o:

```bash
ollama pull llama2
# ou
ollama pull mistral
```

## 🧪 Testar

Depois de configurar, teste novamente:

```bash
cd backend
python check_ollama.py
```

Deve mostrar: `✅ Ollama está configurado e funcionando corretamente!`

## 🔍 Verificações Comuns

### 1. Ollama está instalado?

```bash
ollama --version
```

Deve mostrar a versão (ex: `ollama version is 0.12.11`)

### 2. Servidor está rodando?

Em um terminal, execute:
```bash
ollama serve
```

Ou verifique se está rodando em segundo plano.

### 3. Modelo está disponível?

```bash
ollama list
```

Se não estiver, baixe:
```bash
ollama pull llama2
```

### 4. Configuração no .env está correta?

Verifique o arquivo `backend/.env`:

```env
LLM_PROVIDER=ollama
LLM_MODEL=llama2
OLLAMA_BASE_URL=http://localhost:11434
```

## 🚀 Próximos Passos

Depois que o Ollama estiver funcionando:

1. Reinicie o servidor backend
2. Tente processar um documento novamente
3. Deve funcionar! 🎉

## ❓ Problemas Comuns

### Erro: "Não foi possível conectar ao Ollama"

**Solução:**
- Certifique-se que `ollama serve` está rodando
- Verifique se a porta 11434 está livre
- Tente reiniciar o Ollama

### Erro: "Modelo não encontrado"

**Solução:**
```bash
ollama pull llama2
```

Ou altere o modelo no `.env` para um que você já tem instalado.

### Erro: "Timeout"

**Solução:**
- O modelo pode estar muito lento
- Tente um modelo menor: `ollama pull mistral:7b`
- Ou aumente o timeout no código

### Ollama não inicia

**Solução:**
- Verifique se não há outro processo usando a porta 11434
- Tente reiniciar o computador
- Reinstale o Ollama se necessário

## 📝 Modelos Recomendados

Para este projeto, recomendo:

- **llama2** - Bom equilíbrio entre qualidade e velocidade
- **mistral** - Mais rápido, boa qualidade
- **llama2:13b** - Melhor qualidade, mais lento

Para baixar:
```bash
ollama pull llama2
ollama pull mistral
```

## 🔄 Executar Ollama como Serviço (Opcional)

No Windows, você pode configurar o Ollama para iniciar automaticamente:

1. Abra o "Agendador de Tarefas" do Windows
2. Crie uma nova tarefa que executa `ollama serve` na inicialização

Ou simplesmente deixe um terminal aberto com `ollama serve` rodando.

