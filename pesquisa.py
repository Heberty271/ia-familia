from ddgs import DDGS # <-- Import atualizado para a nova biblioteca
import requests
import json

def buscar_resposta(pergunta):
    print(f"🔍 Pesquisando na internet: {pergunta}")
    try:
        # Faz a busca e converte o resultado explicitamente para uma lista
        resultados = list(DDGS().text(pergunta, region='br-pt', max_results=2))
        
        if not resultados:
            return "Desculpe, não encontrei uma resposta exata para isso na internet."
        
        # Junta os fragmentos de texto (snippets) encontrados
        contexto = " ".join([r.get('body', '') for r in resultados])
        
        # Pede para o LLM local formular uma resposta natural em áudio
        prompt = f"""Você é um assistente virtual gentil. 
Baseado no texto a seguir, responda à pergunta do usuário de forma curta, direta e em português. 
Fale como se estivesse conversando, em no máximo 2 frases. Não invente dados.

Texto encontrado: {contexto}
Pergunta do usuário: {pergunta}
Resposta:"""
        
        url = "http://localhost:11434/api/generate"
        payload = {
            "model": "llama3.2:1b",
            "prompt": prompt,
            "stream": False,
            "options": {
                "temperature": 0.3
            }
        }
        
        resposta_llm = requests.post(url, json=payload).json()
        resposta_final = resposta_llm.get("response", "Houve um erro ao processar o texto.").strip()
        
        print(f"📝 Resumo gerado: {resposta_final}")
        return resposta_final
        
    except Exception as e:
        print(f"⚠️ Erro no módulo de pesquisa: {e}")
        return "Desculpe, estou com dificuldades para acessar a internet no momento."