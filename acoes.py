import subprocess
import threading
import voz
import streaming
import sistema
import pesquisa
import lembretes # <-- NOVO
import recursos  # <-- NOVO

def tarefa_cinema(alvo, plataforma="netflix"):
    voz.falar(f"A preparar {alvo} no {plataforma}.")
    sistema.modo_nao_perturbe(ativar=True)
    sistema.ajustar_brilho("diminuir")
    
    # Roteador de plataformas
    if plataforma == "youtube":
        streaming.reproduzir_youtube(alvo)
    elif plataforma == "prime":
        streaming.reproduzir_prime(alvo)
    elif plataforma == "disney":
        streaming.reproduzir_disney(alvo)
    elif plataforma == "max":
        streaming.reproduzir_max(alvo)
    elif plataforma == "globoplay":
        streaming.reproduzir_globoplay(alvo)
    else:
        streaming.reproduzir_netflix(alvo)
        
    sistema.modo_nao_perturbe(ativar=False)
    sistema.ajustar_brilho("aumentar")
    print("🎬 Sessão de entretenimento encerrada.")

# ... (restante do código igual até chegar na parte de assistir) ...

    


def executar_acao(intencao):
    acao = intencao.get("acao")
    alvo = intencao.get("alvo")
    minutos = intencao.get("minutos") # <-- Pega os minutos (se for um lembrete)
    
    print(f"🧠 Intenção detectada: Ação='{acao}', Alvo='{alvo}'")

    # --- MONITORIZAR SISTEMA ---
    if acao == "monitorizar":
        recursos.relatorio_sistema()

    # --- LEMBRETES ---
    elif acao == "lembrar":
        if minutos:
            lembretes.criar_lembrete(alvo, minutos)
        else:
            voz.falar("Desculpe, não entendi em quantos minutos devo lembrar.")

    # --- PESQUISA NA WEB ---
    elif acao == "perguntar":
        voz.falar("Deixe-me procurar isso para si.") 
        resposta = pesquisa.buscar_resposta(alvo)
        voz.falar(resposta)

    # --- CONTROLE DE HARDWARE ---
    elif acao in ["aumentar", "diminuir"]:
        if "volume" in alvo or "som" in alvo:
            sistema.ajustar_volume(acao)
            return
        elif "brilho" in alvo or "luz" in alvo or "tela" in alvo:
            sistema.ajustar_brilho(acao)
            return

    # --- MODO CINEMA E VÍDEOS ---
    elif acao == "assistir":
        texto_alvo = alvo.lower()
        plataforma_escolhida = "netflix" # Netflix é o padrão se a pessoa não disser o nome do streaming
        
        # Deteta qual é a plataforma falada e limpa o nome do filme
        if "youtube" in texto_alvo:
            plataforma_escolhida = "youtube"
            alvo = texto_alvo.replace("no youtube", "").replace("youtube", "").strip()
        elif "prime" in texto_alvo or "amazon" in texto_alvo:
            plataforma_escolhida = "prime"
            alvo = texto_alvo.replace("no prime", "").replace("na amazon", "").replace("prime video", "").strip()
        elif "disney" in texto_alvo:
            plataforma_escolhida = "disney"
            alvo = texto_alvo.replace("no disney", "").replace("disney plus", "").replace("disney+", "").strip()
        elif "max" in texto_alvo or "hbo" in texto_alvo:
            plataforma_escolhida = "max"
            alvo = texto_alvo.replace("na max", "").replace("hbo", "").strip()
        elif "globoplay" in texto_alvo or "globo play" in texto_alvo:
            plataforma_escolhida = "globoplay"
            alvo = texto_alvo.replace("no globoplay", "").replace("globo play", "").strip()
        else:
            # Se for Netflix, limpa também por precaução
            alvo = texto_alvo.replace("na netflix", "").replace("netflix", "").strip()

        threading.Thread(target=tarefa_cinema, args=(alvo, plataforma_escolhida), daemon=True).start()

    # --- ABRIR APLICATIVOS ---
    elif acao == "abrir_app":
        if "navegador" in alvo or "internet" in alvo:
            voz.falar("A abrir a internet.")
            subprocess.Popen(["xdg-open", "https://www.google.com"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            
        elif "terminal" in alvo:
            voz.falar("A iniciar o terminal.")
            subprocess.Popen(["gnome-terminal"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    
            
    elif acao == "desconhecido":
        print("❓ Intenção não mapeada.")