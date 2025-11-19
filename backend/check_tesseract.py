"""
Script para verificar se o Tesseract está instalado e configurado corretamente
"""
import os
import platform
import shutil

try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    print("⚠️  AVISO: python-dotenv não está instalado. Algumas configurações podem não ser carregadas.")
    print("   💡 Execute: pip install python-dotenv")
    print()

def check_tesseract():
    """Verifica se o Tesseract está instalado"""
    print("🔍 Verificando instalação do Tesseract OCR...\n")
    
    # 1. Verificar variável de ambiente
    env_path = os.getenv('TESSERACT_CMD')
    if env_path:
        print(f"📝 TESSERACT_CMD no .env: {env_path}")
        if os.path.exists(env_path):
            print(f"   ✅ Arquivo existe!")
        else:
            print(f"   ❌ Arquivo NÃO existe!")
        print()
    
    # 2. Verificar PATH
    tesseract_path = shutil.which('tesseract')
    if tesseract_path:
        print(f"✅ Tesseract encontrado no PATH: {tesseract_path}")
    else:
        print("❌ Tesseract NÃO encontrado no PATH")
    print()
    
    # 3. Verificar caminhos comuns (Windows)
    if platform.system() == 'Windows':
        print("🔍 Verificando caminhos comuns no Windows...")
        username = os.getenv('USERNAME', '')
        common_paths = [
            r'C:\Program Files\Tesseract-OCR\tesseract.exe',
            r'C:\Program Files (x86)\Tesseract-OCR\tesseract.exe',
        ]
        
        if username:
            common_paths.append(
                rf'C:\Users\{username}\AppData\Local\Programs\Tesseract-OCR\tesseract.exe'
            )
        
        found = False
        for path in common_paths:
            if os.path.exists(path):
                print(f"   ✅ Encontrado: {path}")
                found = True
            else:
                print(f"   ❌ Não encontrado: {path}")
        
        if not found:
            print("\n❌ Tesseract não encontrado em nenhum caminho comum!")
            print("\n📥 SOLUÇÃO:")
            print("1. Baixe e instale o Tesseract:")
            print("   https://github.com/UB-Mannheim/tesseract/wiki")
            print("\n2. Após instalar, adicione ao arquivo backend/.env:")
            print("   TESSERACT_CMD=C:\\Program Files\\Tesseract-OCR\\tesseract.exe")
            print("   (Ajuste o caminho se necessário)")
    
    # 4. Tentar importar e usar pytesseract
    print("\n🔍 Testando pytesseract...")
    try:
        import pytesseract
        
        # Se tem TESSERACT_CMD no .env, configurar
        if env_path and os.path.exists(env_path):
            pytesseract.pytesseract.tesseract_cmd = env_path
        
        # Tentar obter versão
        version = pytesseract.get_tesseract_version()
        print(f"✅ pytesseract funcionando! Versão do Tesseract: {version}")
        return True
    except Exception as e:
        print(f"❌ Erro ao testar pytesseract: {str(e)}")
        return False

if __name__ == "__main__":
    success = check_tesseract()
    if success:
        print("\n✅ Tesseract está configurado corretamente!")
    else:
        print("\n❌ Tesseract precisa ser instalado/configurado.")
        print("   Veja as instruções acima.")

