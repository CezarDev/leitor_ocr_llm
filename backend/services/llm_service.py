import os
from typing import Optional, Dict
import json
import httpx
from dotenv import load_dotenv

load_dotenv()


class LLMService:
    """
    Serviço para processamento inteligente usando LLM
    Suporta OpenAI API e Ollama (local)
    """
    
    def __init__(self):
        self.openai_api_key = os.getenv("OPENAI_API_KEY")
        self.ollama_base_url = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
        self.llm_provider = os.getenv("LLM_PROVIDER", "ollama")  # "openai" ou "ollama"
        self.model = os.getenv("LLM_MODEL", "llama2")
    
    async def process_text(self, text: str, document_type: str = "unknown") -> Dict:
        """
        Processa texto extraído usando LLM para estruturar dados
        
        Args:
            text: Texto extraído do OCR
            document_type: Tipo de documento (nota_fiscal, boleto, etc)
            
        Returns:
            Dict com dados estruturados
        """
        if self.llm_provider == "openai" and self.openai_api_key:
            return await self._process_with_openai(text, document_type)
        else:
            return await self._process_with_ollama(text, document_type)
    
    async def _process_with_openai(self, text: str, document_type: str) -> Dict:
        """Processa usando OpenAI API"""
        try:
            import openai
            
            client = openai.OpenAI(api_key=self.openai_api_key)
            
            prompt = self._build_prompt(text, document_type)
            
            response = client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": "Você é um especialista em processar documentos fiscais e financeiros. Extraia informações estruturadas de forma precisa."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.1
            )
            
            result_text = response.choices[0].message.content
            
            # Tentar parsear JSON da resposta
            try:
                structured_data = json.loads(result_text)
            except:
                structured_data = {"raw_response": result_text}
            
            return {
                "structured_data": structured_data,
                "summary": self._extract_summary(result_text)
            }
        
        except Exception as e:
            return {
                "structured_data": {"error": str(e)},
                "summary": None
            }
    
    async def _process_with_ollama(self, text: str, document_type: str) -> Dict:
        """Processa usando Ollama (local)"""
        try:
            prompt = self._build_prompt(text, document_type)
            
            async with httpx.AsyncClient(timeout=60.0) as client:
                response = await client.post(
                    f"{self.ollama_base_url}/api/generate",
                    json={
                        "model": self.model,
                        "prompt": prompt,
                        "stream": False,
                        "options": {
                            "temperature": 0.1
                        }
                    }
                )
                
                if response.status_code != 200:
                    raise Exception(f"Erro na API Ollama: {response.status_code}")
                
                result = response.json()
                result_text = result.get("response", "")
            
            # Tentar parsear JSON
            try:
                # Ollama pode retornar texto com markdown, tentar extrair JSON
                if "```json" in result_text:
                    json_start = result_text.find("```json") + 7
                    json_end = result_text.find("```", json_start)
                    json_str = result_text[json_start:json_end].strip()
                    structured_data = json.loads(json_str)
                else:
                    structured_data = json.loads(result_text)
            except:
                structured_data = {"raw_response": result_text}
            
            return {
                "structured_data": structured_data,
                "summary": self._extract_summary(result_text)
            }
        
        except Exception as e:
            return {
                "structured_data": {"error": str(e), "fallback": "Usando processamento básico"},
                "summary": None
            }
    
    def _build_prompt(self, text: str, document_type: str) -> str:
        """Constrói prompt para o LLM"""
        
        if document_type == "nota_fiscal":
            return f"""Analise o seguinte texto extraído de uma NOTA FISCAL e extraia as informações em formato JSON:

{text}

Extraia e retorne APENAS um JSON válido com a seguinte estrutura:
{{
  "tipo": "nota_fiscal",
  "numero": "número da nota fiscal",
  "serie": "série",
  "data_emissao": "data de emissão",
  "cnpj_emitente": "CNPJ do emitente",
  "nome_emitente": "nome/razão social do emitente",
  "cnpj_destinatario": "CNPJ do destinatário (se houver)",
  "nome_destinatario": "nome do destinatário",
  "valor_total": "valor total da nota",
  "itens": [
    {{
      "descricao": "descrição do item",
      "quantidade": "quantidade",
      "valor_unitario": "valor unitário",
      "valor_total": "valor total do item"
    }}
  ],
  "impostos": {{
    "icms": "valor ICMS",
    "ipi": "valor IPI",
    "pis": "valor PIS",
    "cofins": "valor COFINS"
  }}
}}

Se alguma informação não estiver disponível, use null. Retorne APENAS o JSON, sem texto adicional."""

        elif document_type == "boleto":
            return f"""Analise o seguinte texto extraído de um BOLETO e extraia as informações em formato JSON:

{text}

Extraia e retorne APENAS um JSON válido com a seguinte estrutura:
{{
  "tipo": "boleto",
  "codigo_barras": "código de barras",
  "linha_digitavel": "linha digitável",
  "banco": "nome do banco",
  "beneficiario": "nome do beneficiário",
  "pagador": "nome do pagador",
  "valor": "valor do boleto",
  "data_vencimento": "data de vencimento",
  "data_emissao": "data de emissão",
  "nosso_numero": "nosso número",
  "agencia": "agência",
  "conta": "conta"
}}

Se alguma informação não estiver disponível, use null. Retorne APENAS o JSON, sem texto adicional."""

        else:
            return f"""Analise o seguinte texto extraído de um documento e extraia as informações principais em formato JSON:

{text}

Extraia informações relevantes como: valores monetários, datas, nomes, números de documentos, etc.
Retorne um JSON válido com as informações encontradas. Se alguma informação não estiver disponível, use null."""

    def _extract_summary(self, response: str) -> Optional[str]:
        """Extrai resumo da resposta do LLM"""
        # Implementação simples - pode ser melhorada
        if len(response) > 500:
            return response[:500] + "..."
        return response

