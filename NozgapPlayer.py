import webview
import sys
import time
import os

# --- CONFIGURATION ---
APP_TITLE = "NEXUS - CINEMA"
START_URL = "https://dragiv.com/teeuyccz49l/home/dragiv/"
BACKGROUND_COLOR = '#121212'

# --- FONCTION MAGIQUE POUR L'ICÔNE ---
# Cette fonction permet à l'application de trouver l'image "icon.ico" 
# même quand elle est compressée à l'intérieur du fichier .exe
def get_resource_path(relative_path):
    if hasattr(sys, '_MEIPASS'):
        return os.path.join(sys._MEIPASS, relative_path)
    return os.path.join(os.path.abspath("."), relative_path)

# --- ANTI-PUB ---
ADBLOCK_JS = """
var style = document.createElement('style');
style.innerHTML = `
    iframe[src*="youtube"], iframe[src*="google"], iframe[src*="doubleclick"] { display: none !important; }
    div[class*="ad"], div[class*="banner"], div[class*="cookie"] { display: none !important; }
    .pop-under, .overlay, #ads, .a-p-s-txt, .my-5 { display: none !important; visibility: hidden !important; }
    video, .jwplayer, iframe[src*="dragiv"] { display: block !important; visibility: visible !important; opacity: 1 !important; }
`;
document.head.appendChild(style);
window.open = function() { return null; };
"""

def logic(window):
    time.sleep(1)
    while True:
        time.sleep(1)
        try:
            window.evaluate_js(ADBLOCK_JS)
        except:
            break

if __name__ == '__main__':
    # On récupère le chemin de l'icône
    icon_file = get_resource_path("icon.ico")
    
    # Si l'icône n'existe pas (cas d'erreur), on met None
    if not os.path.exists(icon_file):
        icon_file = None

    window = webview.create_window(
        APP_TITLE, 
        START_URL,
        width=1280,
        height=850,
        background_color=BACKGROUND_COLOR,
        confirm_close=True,
        resizable=True
    )

    webview.start(
        func=logic, 
        args=(window,),
        icon=icon_file, # On applique l'icône à la fenêtre
        user_agent='Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36 Edg/120.0.0.0',
        private_mode=False,
        storage_path=None
    )
