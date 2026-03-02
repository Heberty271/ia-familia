import subprocess

def ajustar_volume(acao):
    """Controla o volume via pactl no Zorin OS (PulseAudio/PipeWire)"""
    try:
        if acao == "aumentar":
            # @DEFAULT_SINK@ garante que vai alterar o volume da saída ativa (caixa de som, fone, HDMI)
            subprocess.run(["pactl", "set-sink-volume", "@DEFAULT_SINK@", "+10%"], check=True)
            print("🔊 Volume aumentado.")
            
        elif acao == "diminuir":
            subprocess.run(["pactl", "set-sink-volume", "@DEFAULT_SINK@", "-10%"], check=True)
            print("🔉 Volume diminuído.")
            
        elif acao == "mutar":
            subprocess.run(["pactl", "set-sink-mute", "@DEFAULT_SINK@", "toggle"], check=True)
            print("🔇 Volume mutado/desmutado.")
            
    except subprocess.CalledProcessError as e:
        print(f"⚠️ Erro ao comunicar com o servidor de áudio do Linux: {e}")
    except Exception as e:
        print(f"⚠️ Erro inesperado: {e}")

def ajustar_brilho(acao):
    """Controla o brilho da tela usando o brightnessctl"""
    try:
        if acao == "aumentar":
            subprocess.run(["brightnessctl", "set", "+15%"], check=True, capture_output=True)
            print("☀️ Brilho aumentado.")
        elif acao == "diminuir":
            subprocess.run(["brightnessctl", "set", "15%-"], check=True, capture_output=True)
            print("🔅 Brilho diminuído.")
    except Exception as e:
        print(f"⚠️ Erro ao ajustar brilho. Verifique se o pacote 'brightnessctl' está instalado: {e}")

def modo_nao_perturbe(ativar=True):
    """Controla as notificações nativas do GNOME (Zorin OS)"""
    try:
        estado = "false" if ativar else "true"
        subprocess.run(["gsettings", "set", "org.gnome.desktop.notifications", "show-banners", estado], check=True)
        
        if ativar:
            print("🔕 Modo Não Perturbe ATIVADO (Notificações ocultas).")
        else:
            print("🔔 Modo Não Perturbe DESATIVADO.")
    except Exception as e:
        print(f"⚠️ Erro ao alterar as configurações do GNOME: {e}")