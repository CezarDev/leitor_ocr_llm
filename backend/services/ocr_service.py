import pytesseract
from PIL import Image
from typing import Optional
import os


class OCRService:
    """
    Serviço para extração de texto usando Tesseract OCR
    """
    
    def __init__(self):
        # Configurar caminho do Tesseract se necessário (Windows)
        # Descomente e ajuste se necessário:
        # pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'
        
        # Configurações de OCR otimizadas para documentos em português
        self.config = '--psm 6 -l por+eng'
    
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

