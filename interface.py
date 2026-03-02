import customtkinter as ctk
from PIL import Image
import threading
import pystray
from pystray import MenuItem as item
import escuta
import os

class AssistenteGUI(ctk.CTk):
    def __init__(self):
        super().__init__()
        
        # Configurações da Janela
        self.title("Assistente IA")
        self.geometry("400x600")
        self.resizable(False, False)
        ctk.set_appearance_mode("dark")
        
        # Faz a janela interceptar o botão de "Fechar (X)" para minimizar para a bandeja
        self.protocol('WM_DELETE_WINDOW', self.ocultar_janela)

        # 1. Carregando as Imagens do Personagem (Avatar)
        tamanho_avatar = (180, 180)
        try:
            self.img_dormindo = ctk.CTkImage(Image.open("assets/dormindo.png"), size=tamanho_avatar)
            self.img_ouvindo = ctk.CTkImage(Image.open("assets/ouvindo.png"), size=tamanho_avatar)
            self.img_pensando = ctk.CTkImage(Image.open("assets/pensando.png"), size=tamanho_avatar)
        except Exception as e:
            print("⚠️ Erro ao carregar imagens. Crie a pasta 'assets' com os PNGs. Usando fallback.")
            # Fallback se não achar as imagens
            self.img_dormindo = self.img_ouvindo = self.img_pensando = None

        # 2. Exibindo o Personagem na Tela
        self.avatar_label = ctk.CTkLabel(self, text="", image=self.img_dormindo)
        self.avatar_label.pack(pady=(30, 10))

        # 3. Status e Histórico
        self.label_status = ctk.CTkLabel(self, text="Diga 'assistente'...", font=("Helvetica", 20, "bold"))
        self.label_status.pack(pady=10)
        
        self.textbox_log = ctk.CTkTextbox(self, width=350, height=250, font=("Consolas", 14), fg_color="#1e1e1e")
        self.textbox_log.pack(pady=20)
        self.textbox_log.insert("0.0", "Sistemas online.\n")

        # 4. Threads de Segundo Plano
        self.thread_escuta = threading.Thread(target=self.rodar_motor_voz, daemon=True)
        self.thread_escuta.start()
        
        # Prepara o ícone da bandeja
        self.iniciar_bandeja()

    # --- CONTROLE DA BANDEJA (SYSTEM TRAY) ---
    def iniciar_bandeja(self):
        """Cria o ícone na bandeja em uma thread separada"""
        try:
            imagem_icone = Image.open("assets/icone.png")
        except:
            imagem_icone = Image.new('RGB', (64, 64), color='black') # Ícone preto de emergência
            
        menu = pystray.Menu(
            item('Mostrar', self.mostrar_janela),
            item('Sair', self.encerrar_aplicacao)
        )
        self.icone_bandeja = pystray.Icon("ZorinAI", imagem_icone, "Assistente", menu)
        
        # Roda a bandeja numa thread para não travar a interface gráfica
        threading.Thread(target=self.icone_bandeja.run, daemon=True).start()

    def ocultar_janela(self):
        """Esconde a janela, mas mantém o programa rodando na bandeja"""
        self.withdraw()

    def mostrar_janela(self):
        """Traz a janela de volta da bandeja"""
        self.deiconify()

    def encerrar_aplicacao(self):
        """Fecha tudo definitivamente"""
        self.icone_bandeja.stop()
        self.quit()

    # --- CONTROLE DA IA E AVATAR ---
    def rodar_motor_voz(self):
        escuta.iniciar_assistente(callback_status=self.atualizar_interface, callback_log=self.adicionar_log)

    def atualizar_interface(self, texto):
        """Atualiza o texto e a expressão do personagem"""
        if "ATIVADO" in texto:
            cor = "#2ecc71" # Verde
            imagem = self.img_ouvindo
        elif "Pensando" in texto:
            cor = "#3498db" # Azul
            imagem = self.img_pensando
        else:
            cor = "#ffffff" # Branco (Dormindo)
            imagem = self.img_dormindo

        # Atualiza a cor do texto e a imagem do avatar
        self.label_status.configure(text=texto, text_color=cor)
        if imagem:
            self.avatar_label.configure(image=imagem)

    def adicionar_log(self, texto):
        self.textbox_log.insert("end", texto + "\n")
        self.textbox_log.see("end")

if __name__ == "__main__":
    app = AssistenteGUI()
    app.mainloop()