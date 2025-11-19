"""
Script para verificar se o Ollama está instalado e configurado corretamente
"""
import os
import sys
import shutil

try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    print("⚠️  AVISO: python-dotenv não está instalado. Algumas configurações podem não ser carregadas.")
    print("   💡 Execute: pip install python-dotenv")
    print()

try:
    import httpx
except ImportError:
    print("❌ ERRO: httpx não está instalado!")
    print("   💡 Execute: pip install httpx")
    print("   💡 Ou instale todas as dependências: pip install -r requirements.txt")
    print()
    sys.exit(1)

def check_ollama():
    """Verifica se o Ollama está instalado e funcionando"""
    print("🔍 Verificando instalação do Ollama...\n")
    
    # 1. Verificar se ollama está no PATH
    ollama_path = shutil.which('ollama')
    if ollama_path:
        print(f"✅ Ollama encontrado no PATH: {ollama_path}")
    else:
        print("❌ Ollama NÃO encontrado no PATH")
        print("   💡 Dica: Instale o Ollama de https://ollama.ai")
    print()
    
    # 2. Verificar configuração no .env
    ollama_base_url = os.getenv('OLLAMA_BASE_URL', 'http://localhost:11434')
    llm_provider = os.getenv('LLM_PROVIDER', 'ollama')
    llm_model = os.getenv('LLM_MODEL', 'llama2')
    
    print("📝 Configuração do .env:")
    print(f"   LLM_PROVIDER: {llm_provider}")
    print(f"   OLLAMA_BASE_URL: {ollama_base_url}")
    print(f"   LLM_MODEL: {llm_model}")
    print()
    
    # 3. Verificar se o servidor Ollama está rodando
    print("🔍 Verificando se o servidor Ollama está rodando...")
    try:
        with httpx.Client(timeout=5.0) as client:
            response = client.get(f"{ollama_base_url}/api/tags")
            if response.status_code == 200:
                print(f"✅ Servidor Ollama está rodando em {ollama_base_url}")
                
                # Listar modelos disponíveis
                try:
                    models_data = response.json()
                    models = models_data.get('models', [])
                    if models:
                        print(f"\n📦 Modelos disponíveis ({len(models)}):")
                        for model in models:
                            model_name = model.get('name', 'unknown')
                            print(f"   - {model_name}")
                    else:
                        print("\n⚠️  Nenhum modelo encontrado!")
                        print(f"   💡 Execute: ollama pull {llm_model}")
                except:
                    pass
            else:
                print(f"❌ Servidor respondeu com status {response.status_code}")
                return False
    except httpx.ConnectError:
        print(f"❌ Não foi possível conectar ao servidor Ollama em {ollama_base_url}")
        print("\n💡 SOLUÇÃO:")
        print("   1. Certifique-se que o Ollama está instalado")
        print("   2. Inicie o servidor Ollama:")
        print("      - Abra um novo terminal")
        print("      - Execute: ollama serve")
        print("   3. Ou verifique se o Ollama está rodando como serviço")
        return False
    except Exception as e:
        print(f"❌ Erro ao verificar servidor: {str(e)}")
        return False
    
    # 4. Verificar se o modelo específico está disponível
    print(f"\n🔍 Verificando se o modelo '{llm_model}' está disponível...")
    try:
        with httpx.Client(timeout=10.0) as client:
            # Tentar gerar algo simples para testar o modelo
            response = client.post(
                f"{ollama_base_url}/api/generate",
                json={
                    "model": llm_model,
                    "prompt": "test",
                    "stream": False
                },
                timeout=15.0
            )
            if response.status_code == 200:
                print(f"✅ Modelo '{llm_model}' está funcionando!")
                return True
            else:
                print(f"❌ Erro ao testar modelo: status {response.status_code}")
                print(f"   💡 Execute: ollama pull {llm_model}")
                return False
    except Exception as e:
        error_msg = str(e)
        if "model" in error_msg.lower() or "not found" in error_msg.lower():
            print(f"❌ Modelo '{llm_model}' não encontrado!")
            print(f"   💡 Execute: ollama pull {llm_model}")
        else:
            print(f"❌ Erro ao testar modelo: {error_msg}")
        return False

if __name__ == "__main__":
    print("=" * 60)
    print("🔍 VERIFICAÇÃO DO OLLAMA")
    print("=" * 60)
    print()
    
    success = check_ollama()
    
    print()
    print("=" * 60)
    if success:
        print("✅ Ollama está configurado e funcionando corretamente!")
    else:
        print("❌ Ollama precisa ser configurado.")
        print("\n📖 Instruções:")
        print("1. Instale o Ollama: https://ollama.ai")
        print("2. Inicie o servidor: ollama serve")
        print("3. Baixe um modelo: ollama pull llama2")
        print("4. Configure o .env se necessário")
    print("=" * 60)

