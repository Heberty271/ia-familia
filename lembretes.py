import threading
import voz

def disparar_lembrete(tarefa):
    """Função que é executada quando o tempo acaba"""
    print(f"\n⏰ [ALERTA] Lembrete: {tarefa}")
    # Repete duas vezes para garantir que a pessoa ouve
    voz.falar(f"Atenção! Lembrete para: {tarefa}.")
    voz.falar(f"Repetindo, lembrete para: {tarefa}.")

def criar_lembrete(tarefa, minutos):
    """Configura o temporizador sem bloquear o sistema"""
    try:
        minutos_float = float(minutos)
        segundos = minutos_float * 60
        
        texto_confirmacao = f"Lembrete configurado. Eu aviso-o sobre {tarefa} daqui a {int(minutos_float)} minutos."
        print(f"⏱️ {texto_confirmacao}")
        voz.falar(texto_confirmacao)
        
        # Cria uma thread de temporizador
        timer = threading.Timer(segundos, disparar_lembrete, args=(tarefa,))
        timer.daemon = True
        timer.start()
        
    except Exception as e:
        print(f"⚠️ Erro ao criar lembrete: {e}")
        voz.falar("Desculpe, não consegui entender o tempo para o lembrete.")