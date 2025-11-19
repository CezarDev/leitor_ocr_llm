from PIL import Image
from typing import Dict
import re
from .ocr_service import OCRService
from .llm_service import LLMService


class DocumentProcessor:
    """
    Processador principal que combina OCR + LLM para processar documentos
    """
    
    def __init__(self, ocr_service: OCRService, llm_service: LLMService):
        self.ocr_service = ocr_service
        self.llm_service = llm_service
    
    async def process(self, image: Image.Image, filename: str = "") -> Dict:
        """
        Processa um documento completo: OCR + LLM
        
        Args:
            image: Imagem do documento
            filename: Nome do arquivo (opcional, para ajudar na identificação)
            
        Returns:
            Dict com texto, dados estruturados e tipo de documento
        """
        # 1. Extrair texto com OCR
        text = self.ocr_service.extract_text(image)
        
        if not text or len(text.strip()) < 10:
            raise Exception("Não foi possível extrair texto suficiente do documento")
        
        # 2. Identificar tipo de documento
        document_type = self._identify_document_type(text, filename)
        
        # 3. Processar com LLM
        llm_result = await self.llm_service.process_text(text, document_type)
        
        return {
            "text": text,
            "structured_data": llm_result.get("structured_data", {}),
            "document_type": document_type,
            "summary": llm_result.get("summary")
        }
    
    def _identify_document_type(self, text: str, filename: str = "") -> str:
        """
        Identifica o tipo de documento baseado no texto e nome do arquivo
        """
        text_lower = text.lower()
        filename_lower = filename.lower()
        
        # Palavras-chave para nota fiscal
        nf_keywords = [
            "nota fiscal", "nf-e", "nfe", "cnpj", "icms", "nfse", "nfe-e", "nf", 
            "emitente", "destinatário", "cfop"
        ]
        
        # Palavras-chave para boleto
        boleto_keywords = [
            "boleto", "código de barras", "linha digitável",
            "vencimento", "beneficiário", "pagador", "nosso número"
        ]
        
        nf_score = sum(1 for keyword in nf_keywords if keyword in text_lower)
        boleto_score = sum(1 for keyword in boleto_keywords if keyword in text_lower)
        
        # Verificar também no nome do arquivo
        if "nf" in filename_lower or "nota" in filename_lower:
            nf_score += 2
        if "boleto" in filename_lower:
            boleto_score += 2
        
        # Verificar padrões específicos
        if re.search(r'\d{44}', text):  # Código de barras de boleto
            boleto_score += 3
        
        if re.search(r'nf[-\s]?e?\s*:?\s*\d+', text_lower, re.IGNORECASE):
            nf_score += 2
        
        # Decidir tipo
        if boleto_score > nf_score and boleto_score > 0:
            return "boleto"
        elif nf_score > 0:
            return "nota_fiscal"
        else:
            return "documento_generico"

