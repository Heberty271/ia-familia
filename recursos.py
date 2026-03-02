import psutil
import voz

def relatorio_sistema():
    """Lê o uso de CPU e RAM e fala em voz alta"""
    print("📊 A ler sensores do sistema...")
    # interval=1 faz o psutil esperar 1 segundo para medir a média real de uso do CPU
    cpu = psutil.cpu_percent(interval=1)
    ram = psutil.virtual_memory().percent
    
    texto = f"O processador está com {cpu} por cento de utilização. A memória RAM está a {ram} por cento."
    print(f"💻 {texto}")
    voz.falar(texto)