from PIL import Image
import os

# Garante que a pasta existe
os.makedirs("assets", exist_ok=True)

# Cria imagens coloridas simples de 200x200 pixels
Image.new('RGB', (200, 200), color='#555555').save("assets/dormindo.png") # Cinza
Image.new('RGB', (200, 200), color='#2ecc71').save("assets/ouvindo.png")  # Verde
Image.new('RGB', (200, 200), color='#3498db').save("assets/pensando.png") # Azul

# Cria o ícone da bandeja (menorzinho, 64x64)
Image.new('RGB', (64, 64), color='#f1c40f').save("assets/icone.png")      # Amarelo

print("✅ Imagens de teste geradas com sucesso na pasta 'assets'!")