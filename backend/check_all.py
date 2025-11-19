"""
Script para verificar se Tesseract e Ollama estão configurados corretamente
"""
import sys
import os

# Adicionar o diretório atual ao path para importar os módulos
sys.path.insert(0, os.path.dirname(__file__))

def check_dependencies():
    """Verifica se as dependências estão instaladas"""
    missing = []
    
    try:
        import dotenv
    except ImportError:
        missing.append("python-dotenv")
    
    try:
        import httpx
    except ImportError:
        missing.append("httpx")
    
    try:
        import pytesseract
    except ImportError:
        missing.append("pytesseract")
    
    if missing:
        print("⚠️  DEPENDÊNCIAS NÃO INSTALADAS!")
        print()
        print("As seguintes dependências estão faltando:")
        for dep in missing:
            print(f"   - {dep}")
        print()
        print("💡 SOLUÇÃO:")
        print("   1. Ative o ambiente virtual:")
        print("      Windows: venv\\Scripts\\activate")
        print("      Linux/Mac: source venv/bin/activate")
        print()
        print("   2. Instale as dependências:")
        print("      pip install -r requirements.txt")
        print()
        return False
    
    return True

def check_all():
    """Verifica Tesseract e Ollama"""
    print("=" * 60)
    print("🔍 VERIFICAÇÃO COMPLETA DO SISTEMA")
    print("=" * 60)
    print()
    
    # Verificar dependências primeiro
    if not check_dependencies():
        print("=" * 60)
        return 1
    
    results = {
        "tesseract": False,
        "ollama": False
    }
    
    # Verificar Tesseract
    print("1️⃣  VERIFICANDO TESSERACT OCR")
    print("-" * 60)
    try:
        from check_tesseract import check_tesseract
        results["tesseract"] = check_tesseract()
    except ImportError as e:
        print(f"❌ Erro ao importar módulo: {e}")
        print("   💡 Certifique-se que está no ambiente virtual e as dependências estão instaladas")
    except Exception as e:
        print(f"❌ Erro ao verificar Tesseract: {e}")
    print()
    
    # Verificar Ollama
    print("2️⃣  VERIFICANDO OLLAMA")
    print("-" * 60)
    try:
        from check_ollama import check_ollama
        results["ollama"] = check_ollama()
    except ImportError as e:
        print(f"❌ Erro ao importar módulo: {e}")
        print("   💡 Certifique-se que está no ambiente virtual e as dependências estão instaladas")
    except Exception as e:
        print(f"❌ Erro ao verificar Ollama: {e}")
    print()
    
    # Resumo
    print("=" * 60)
    print("📊 RESUMO")
    print("=" * 60)
    print()
    
    if results["tesseract"]:
        print("✅ Tesseract: OK")
    else:
        print("❌ Tesseract: PROBLEMA")
        print("   💡 Execute: python check_tesseract.py")
        print("   📖 Veja: SOLUCAO_TESSERACT.md")
    
    if results["ollama"]:
        print("✅ Ollama: OK")
    else:
        print("❌ Ollama: PROBLEMA")
        print("   💡 Execute: python check_ollama.py")
        print("   📖 Veja: SOLUCAO_OLLAMA.md")
    
    print()
    
    if all(results.values()):
        print("🎉 TUDO OK! Sistema pronto para uso!")
        return 0
    else:
        print("⚠️  Alguns componentes precisam de atenção.")
        print("   Siga as instruções acima para resolver.")
        return 1

if __name__ == "__main__":
    exit_code = check_all()
    sys.exit(exit_code)

