"""
Script para verificar se o ambiente está configurado corretamente
"""
import sys
import os

def check_venv():
    """Verifica se está em um ambiente virtual"""
    in_venv = (
        hasattr(sys, 'real_prefix') or
        (hasattr(sys, 'base_prefix') and sys.base_prefix != sys.prefix)
    )
    
    if not in_venv:
        print("⚠️  AMBIENTE VIRTUAL NÃO ESTÁ ATIVO!")
        print()
        print("💡 SOLUÇÃO:")
        print("   Windows: venv\\Scripts\\activate")
        print("   Linux/Mac: source venv/bin/activate")
        print()
        print("   Depois execute novamente este script.")
        return False
    
    print("✅ Ambiente virtual está ativo")
    return True

def check_dependencies():
    """Verifica se as dependências estão instaladas"""
    required = {
        "dotenv": "python-dotenv",
        "httpx": "httpx",
        "pytesseract": "pytesseract",
        "fastapi": "fastapi",
        "PIL": "Pillow"
    }
    
    missing = []
    
    for module, package in required.items():
        try:
            if module == "PIL":
                __import__("PIL")
            else:
                __import__(module)
        except ImportError:
            missing.append(package)
    
    if missing:
        print("⚠️  DEPENDÊNCIAS FALTANDO!")
        print()
        print("As seguintes dependências precisam ser instaladas:")
        for dep in missing:
            print(f"   - {dep}")
        print()
        print("💡 SOLUÇÃO:")
        print("   pip install -r requirements.txt")
        print()
        return False
    
    print("✅ Todas as dependências estão instaladas")
    return True

def main():
    print("=" * 60)
    print("🔍 VERIFICAÇÃO DO AMBIENTE")
    print("=" * 60)
    print()
    
    venv_ok = check_venv()
    print()
    
    if not venv_ok:
        print("=" * 60)
        print("❌ Configure o ambiente virtual primeiro!")
        print("=" * 60)
        return 1
    
    deps_ok = check_dependencies()
    print()
    
    if not deps_ok:
        print("=" * 60)
        print("❌ Instale as dependências primeiro!")
        print("=" * 60)
        return 1
    
    print("=" * 60)
    print("✅ Ambiente configurado corretamente!")
    print("=" * 60)
    print()
    print("Agora você pode executar:")
    print("   python check_all.py  # Verificar Tesseract e Ollama")
    print("   python main.py       # Iniciar servidor")
    print()
    
    return 0

if __name__ == "__main__":
    sys.exit(main())

