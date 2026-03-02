import requests
import json

def extrair_intencao(texto_usuario):
    """
    Envia o texto para o LLM local usando Few-Shot Prompting e Temperatura Zero
    para garantir extrema precisão na extração do JSON.
    """
    prompt = f"""Você é um classificador de comandos. 
Sua ÚNICA função é retornar um objeto JSON estrito. Não escreva texto fora do JSON.

Ações permitidas: "abrir_app", "assistir", "aumentar", "diminuir", "perguntar", "monitorizar", "lembrar", "desconhecido"

Se a ação for "lembrar", você DEVE adicionar a chave "minutos" com o valor numérico (apenas o número).

Exemplos:
Comando: "como está o uso do computador"
{{"acao": "monitorizar", "alvo": "sistema"}}

Comando: "lembra-me de desligar o forno em 15 minutos"
{{"acao": "lembrar", "alvo": "desligar o forno", "minutos": 15}}

Comando: "lembre-me de tomar o remédio daqui a 5 minutos"
{{"acao": "lembrar", "alvo": "tomar o remédio", "minutos": 5}}

Comando: "quem descobriu o brasil"
{{"acao": "perguntar", "alvo": "quem descobriu o brasil"}}

Comando: "aumentar o volume"
{{"acao": "aumentar", "alvo": "volume"}}

Agora é a sua vez. Analise o comando abaixo e retorne APENAS o JSON correspondente:
Comando: "{texto_usuario}"
"""

    url = "http://localhost:11434/api/generate"
    payload = {
        "model": "llama3.2:1b", # O modelo que você está usando
        "prompt": prompt,
        "format": "json",
        "stream": False,
        "options": {
            "temperature": 0.0 # Trava a IA para ser 100% lógica e 0% criativa
        }
    }

    try:
        response = requests.post(url, json=payload)
        response.raise_for_status()
        resultado = response.json()
        
        # Converte a string JSON para dicionário
        texto_limpo = resultado['response'].strip()
        intencao = json.loads(texto_limpo)
        return intencao
        
    except json.JSONDecodeError:
        print("⚠️ Erro: O modelo não retornou um JSON válido.")
        return {"acao": "desconhecido", "alvo": "nenhum"}
    except Exception as e:
        print(f"⚠️ Erro na comunicação com o Ollama: {e}")
        return {"acao": "erro", "alvo": "nenhum"}