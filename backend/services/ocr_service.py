import pytesseract
from PIL import Image
from typing import Optional
import os
import platform
import shutil
from dotenv import load_dotenv

load_dotenv()


class OCRService:
    """
    Serviço para extração de texto usando Tesseract OCR
    """
    
    def __init__(self):
        # Configurar caminho do Tesseract automaticamente
        self._setup_tesseract_path()
        
        # Verificar se Tesseract está disponível
        self._verify_tesseract()
        
        # Configurações de OCR otimizadas para documentos em português
        self.config = '--psm 6 -l por+eng'
    
    def _setup_tesseract_path(self):
        """Configura o caminho do Tesseract automaticamente"""
        # 1. Verificar variável de ambiente do .env
        env_path = os.getenv('TESSERACT_CMD')
        if env_path and os.path.exists(env_path):
            pytesseract.pytesseract.tesseract_cmd = env_path
            print(f"✅ Tesseract configurado via .env: {env_path}")
            return
        
        # 2. Se já está no PATH, não precisa configurar
        if shutil.which('tesseract'):
            print("✅ Tesseract encontrado no PATH")
            return
        
        # 3. Tentar caminhos comuns no Windows
        if platform.system() == 'Windows':
            username = os.getenv('USERNAME', '')
            common_paths = [
                r'C:\Program Files\Tesseract-OCR\tesseract.exe',
                r'C:\Program Files (x86)\Tesseract-OCR\tesseract.exe',
            ]
            
            if username:
                common_paths.append(
                    rf'C:\Users\{username}\AppData\Local\Programs\Tesseract-OCR\tesseract.exe'
                )
            
            for path in common_paths:
                if os.path.exists(path):
                    pytesseract.pytesseract.tesseract_cmd = path
                    print(f"✅ Tesseract encontrado automaticamente: {path}")
                    return
        
        # Se chegou aqui, não encontrou - será verificado no _verify_tesseract
    
    def _verify_tesseract(self):
        """Verifica se o Tesseract está instalado e acessível"""
        try:
            # Tentar obter versão do Tesseract
            version = pytesseract.get_tesseract_version()
            print(f"✅ Tesseract OK! Versão: {version}")
        except Exception as e:
            error_msg = self._get_installation_instructions()
            print(f"\n❌ ERRO: Tesseract não encontrado!\n{error_msg}\n")
            # Não levanta exceção aqui, deixa falhar quando tentar usar
            # Isso permite que o servidor inicie mesmo sem Tesseract
    
    def _get_installation_instructions(self) -> str:
        """Retorna instruções de instalação baseadas no sistema operacional"""
        system = platform.system()
        
        if system == 'Windows':
            return """
📥 INSTALAÇÃO DO TESSERACT OCR (Windows):

1. Baixe o instalador:
   https://github.com/UB-Mannheim/tesseract/wiki

2. Instale o Tesseract (anote o caminho de instalação)

3. Configure o caminho no arquivo backend/.env:
   TESSERACT_CMD=C:\\Program Files\\Tesseract-OCR\\tesseract.exe

   OU adicione ao PATH do Windows:
   - Painel de Controle > Sistema > Variáveis de Ambiente
   - Adicione: C:\\Program Files\\Tesseract-OCR

4. Reinicie o servidor backend
"""
        elif system == 'Linux':
            return """
📥 INSTALAÇÃO DO TESSERACT OCR (Linux):

Execute no terminal:
sudo apt-get update
sudo apt-get install tesseract-ocr
sudo apt-get install tesseract-ocr-por  # Português

Depois reinicie o servidor backend
"""
        elif system == 'Darwin':  # macOS
            return """
📥 INSTALAÇÃO DO TESSERACT OCR (macOS):

Execute no terminal:
brew install tesseract
brew install tesseract-lang

Depois reinicie o servidor backend
"""
        else:
            return """
📥 INSTALAÇÃO DO TESSERACT OCR:

Por favor, consulte a documentação oficial:
https://github.com/tesseract-ocr/tesseract
"""
    
    def extract_text(self, image: Image.Image) -> str:
        """
        Extrai texto de uma imagem usando OCR
        
        Args:
            image: Imagem PIL
            
        Returns:
            Texto extraído
        """
        try:
            # Converter para RGB se necessário
            if image.mode != 'RGB':
                image = image.convert('RGB')
            
            # Aplicar OCR
            text = pytesseract.image_to_string(image, config=self.config)
            
            return text.strip()
        
        except Exception as e:
            raise Exception(f"Erro ao extrair texto: {str(e)}")
    
    def extract_with_confidence(self, image: Image.Image) -> dict:
        """
        Extrai texto com informações de confiança
        
        Returns:
            Dict com 'text' e 'confidence'
        """
        try:
            if image.mode != 'RGB':
                image = image.convert('RGB')
            
            # Extrair dados detalhados
            data = pytesseract.image_to_data(image, config=self.config, output_type=pytesseract.Output.DICT)
            
            text_parts = []
            confidences = []
            
            for i, conf in enumerate(data['conf']):
                if int(conf) > 0:
                    text_parts.append(data['text'][i])
                    confidences.append(int(conf))
            
            text = ' '.join(text_parts)
            avg_confidence = sum(confidences) / len(confidences) if confidences else 0
            
            return {
                "text": text.strip(),
                "confidence": avg_confidence,
                "word_count": len(text_parts)
            }
        
        except Exception as e:
            raise Exception(f"Erro ao extrair texto com confiança: {str(e)}")

