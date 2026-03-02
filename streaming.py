from playwright.sync_api import sync_playwright
import time

def reproduzir_netflix(nome_conteudo):
    print(f"🎬 Iniciando automação para assistir: {nome_conteudo}")
    with sync_playwright() as p:
        navegador = p.chromium.launch_persistent_context(
            user_data_dir="./perfil_navegador",
            headless=False,
            no_viewport=True, # <-- Fim das bordas pretas!
            args=['--start-maximized']
        )
        pagina = navegador.new_page()
        pagina.goto(f"https://www.netflix.com/search?q={nome_conteudo}")
        
        try:
            # 1. Verifica login
            if pagina.locator('a[href="/login"]').is_visible(timeout=5000):
                print("⚠️ Tela de login detectada! Você tem 5 minutos para logar.")
                pagina.wait_for_timeout(300000)
                return

            # 2. Pula a tela de perfis clicando no perfil "Gilmar"
            if pagina.locator('.profile-name').is_visible(timeout=5000):
                print("👥 Tela de perfis detectada! Selecionando o perfil 'Gilmar'...")
                perfil = pagina.locator('text="Gilmar"').first
                if perfil.is_visible():
                    perfil.click()
                    time.sleep(3)
                    # Refaz a busca, pois a Netflix perde a pesquisa ao trocar de perfil
                    pagina.goto(f"https://www.netflix.com/search?q={nome_conteudo}")

            # 3. Busca o filme e dá o Play
            pagina.wait_for_selector(".title-card", timeout=15000)
            pagina.locator(".title-card").first.click()
            time.sleep(2)
            
            botao_play = pagina.locator('button:has-text("Assistir"), a:has-text("Assistir"), .color-primary').first
            botao_play.click()
            
            # Coloca em tela cheia
            time.sleep(3)
            pagina.keyboard.press("f")
            print("🍿 Reprodução da Netflix iniciada em tela cheia!")
            
            # Aguarda o usuário fechar a janela no 'X'
            pagina.wait_for_event("close")
            
        except Exception as e:
            print(f"⚠️ Erro na automação da Netflix: {e}")
            pagina.wait_for_timeout(30000)
        finally:
            navegador.close()

def reproduzir_youtube(nome_video):
    print(f"▶️ Iniciando YouTube para buscar: {nome_video}")
    with sync_playwright() as p:
        navegador = p.chromium.launch_persistent_context(
            user_data_dir="./perfil_navegador", headless=False, no_viewport=True, args=['--start-maximized']
        )
        pagina = navegador.new_page()
        pagina.goto(f"https://www.youtube.com/results?search_query={nome_video}")
        
        try:
            pagina.wait_for_selector('ytd-video-renderer a#video-title', timeout=10000)
            primeiro_video = pagina.locator('ytd-video-renderer a#video-title').first
            primeiro_video.click()
            time.sleep(3)
            
            # Tenta pular o anúncio
            try:
                botao_pular = pagina.locator('.ytp-ad-skip-button, .ytp-ad-skip-button-modern').first
                if botao_pular.is_visible(timeout=5000):
                    botao_pular.click()
                    print("⏭️ Anúncio pulado.")
            except:
                pass
                
            pagina.keyboard.press("f")
            print("🍿 Reprodução do YouTube iniciada!")
            pagina.wait_for_event("close")
            
        except Exception as e:
            print(f"⚠️ Erro no YouTube: {e}")
        finally:
            navegador.close()

def reproduzir_prime(nome_conteudo):
    print(f"🎬 A iniciar Amazon Prime Video para: {nome_conteudo}")
    with sync_playwright() as p:
        navegador = p.chromium.launch_persistent_context(
            user_data_dir="./perfil_navegador", headless=False, no_viewport=True, args=['--start-maximized']
        )
        pagina = navegador.new_page()
        pagina.goto(f"https://www.primevideo.com/search/?phrase={nome_conteudo}")
        
        try:
            if pagina.locator('a[href*="/region-restriction/"]').is_visible(timeout=5000):
                 print("⚠️ Ecrã de login detetado no Prime! Tem 5 minutos para iniciar sessão.")
                 pagina.wait_for_timeout(300000)
                 return
            
            pagina.wait_for_timeout(3000)
            pagina.locator('.av-beard-title-link, .av-grid-packshot').first.click()
            time.sleep(2)
            pagina.locator('a:has-text("Reproduzir"), a:has-text("Assistir"), button:has-text("Reproduzir")').first.click()
            time.sleep(3)
            pagina.keyboard.press("f")
            pagina.wait_for_event("close")
        except Exception as e:
            print(f"⚠️ Erro no Prime Video: {e}")
            pagina.wait_for_timeout(30000)
        finally:
            navegador.close()

def reproduzir_disney(nome_conteudo):
    print(f"🎬 A iniciar Disney+ para: {nome_conteudo}")
    with sync_playwright() as p:
        navegador = p.chromium.launch_persistent_context(
            user_data_dir="./perfil_navegador", headless=False, no_viewport=True, args=['--start-maximized']
        )
        pagina = navegador.new_page()
        pagina.goto(f"https://www.disneyplus.com/pt-br/search?q={nome_conteudo}")
        
        try:
            if pagina.locator('button:has-text("Entrar"), a:has-text("Entrar")').is_visible(timeout=5000):
                 print("⚠️ Ecrã de login detetado no Disney+!")
                 pagina.wait_for_timeout(300000)
                 return

            pagina.wait_for_selector('[data-testid="search-result"]', timeout=15000)
            pagina.locator('[data-testid="search-result"]').first.click()
            time.sleep(2)
            pagina.locator('button:has-text("Assistir"), button:has-text("Reproduzir")').first.click()
            time.sleep(3)
            pagina.keyboard.press("f")
            pagina.wait_for_event("close")
        except Exception as e:
            print(f"⚠️ Erro no Disney+: {e}")
            pagina.wait_for_timeout(30000)
        finally:
            navegador.close()

def reproduzir_max(nome_conteudo):
    print(f"🎬 A iniciar Max para: {nome_conteudo}")
    with sync_playwright() as p:
        navegador = p.chromium.launch_persistent_context(
            user_data_dir="./perfil_navegador", headless=False, no_viewport=True, args=['--start-maximized']
        )
        pagina = navegador.new_page()
        pagina.goto(f"https://play.max.com/search?q={nome_conteudo}")
        
        try:
            pagina.wait_for_timeout(5000)
            pagina.locator('a[data-testid="default-click-target"]').first.click()
            time.sleep(3)
            pagina.locator('div[role="button"]:has-text("Reproduzir")').first.click()
            time.sleep(3)
            pagina.keyboard.press("f")
            pagina.wait_for_event("close")
        except Exception as e:
            print(f"⚠️ Erro no Max: {e}")
            pagina.wait_for_timeout(30000)
        finally:
            navegador.close()
            
def reproduzir_globoplay(nome_conteudo):
    print(f"🎬 A iniciar Globoplay para: {nome_conteudo}")
    with sync_playwright() as p:
        navegador = p.chromium.launch_persistent_context(
            user_data_dir="./perfil_navegador", headless=False, no_viewport=True, args=['--start-maximized']
        )
        pagina = navegador.new_page()
        pagina.goto(f"https://globoplay.globo.com/busca/?q={nome_conteudo}")
        
        try:
            pagina.wait_for_timeout(3000)
            pagina.locator('.title-card').first.click()
            time.sleep(2)
            pagina.locator('button:has-text("Assista"), a:has-text("Assista")').first.click()
            time.sleep(3)
            pagina.keyboard.press("f")
            pagina.wait_for_event("close")
        except Exception as e:
            print(f"⚠️ Erro no Globoplay: {e}")
            pagina.wait_for_timeout(30000)
        finally:
            navegador.close()