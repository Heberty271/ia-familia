import os
import json
import pyaudio
from vosk import Model, KaldiRecognizer
import acoes
import nlp

os.environ['VOSK_LOG_LEVEL'] = '-1'
WAKE_WORD = "assistente" 

# Adicionamos callbacks que, por padrão, jogam no terminal (para não quebrar o código antigo)
def iniciar_assistente(callback_status=print, callback_log=print):
    callback_log("🧠 Carregando modelo de voz offline...")
    if not os.path.exists("model"):
        callback_log("Erro: Pasta 'model' não encontrada.")
        return

    modelo = Model("model")
    reconhecedor = KaldiRecognizer(modelo, 16000)

    p = pyaudio.PyAudio()
    stream = p.open(format=pyaudio.paInt16, 
                    channels=1, 
                    rate=16000, 
                    input=True, 
                    frames_per_buffer=8000)
    
    stream.start_stream()
    callback_status(f"💤 Stand-by. Diga '{WAKE_WORD}'...")
    callback_log("✅ Sistema pronto e ouvindo.")
    
    ouvindo_comando = False

    try:
        while True:
            data = stream.read(4000, exception_on_overflow=False)
            
            if reconhecedor.AcceptWaveform(data):
                resultado = json.loads(reconhecedor.Result())
                texto = resultado.get("text", "")
                
                if texto:
                    if not ouvindo_comando:
                        if WAKE_WORD in texto:
                            callback_status("🟢 [ATIVADO] Pode falar...")
                            ouvindo_comando = True
                    else:
                        callback_log(f"\n🗣️ Você: '{texto}'")
                        callback_status("🤖 Pensando...")
                        
                        # --- CÉREBRO E EXECUÇÃO ---
                        intencao = nlp.extrair_intencao(texto)
                        acao = intencao.get('acao')
                        alvo = intencao.get('alvo')
                        
                        callback_log(f"🧠 Intenção: {acao} -> {alvo}")
                        acoes.executar_acao(intencao)
                        # ------------------------
                        
                        callback_status(f"💤 Stand-by. Diga '{WAKE_WORD}'...")
                        ouvindo_comando = False
                        
    except KeyboardInterrupt:
        callback_log("\n🛑 Encerrando o assistente.")
        stream.stop_stream()
        stream.close()
        p.terminate()

if __name__ == "__main__":
    iniciar_assistente()