#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
CONTRE_WEB - Cloneur Complet de Sites Web
Développé par les hacker_tchadien

Extrait et enregistre tout le code HTML, CSS, JavaScript, images,
fonts et ressources d'un site web pour une copie locale complète.
"""

import os
import sys
import re
import json
import time
import hashlib
import urllib.parse
import urllib.request
from pathlib import Path
from datetime import datetime
from concurrent.futures import ThreadPoolExecutor, as_completed

try:
    import requests
    from bs4 import BeautifulSoup
    from colorama import init, Fore, Style
    init(autoreset=True)
except ImportError:
    print("[!] Installation des dépendances...")
    os.system(f"{sys.executable} -m pip install requests beautifulsoup4 colorama lxml -q")
    import requests
    from bs4 import BeautifulSoup
    from colorama import init, Fore, Style
    init(autoreset=True)


# ═══════════════════════════════════════════════════════════════════════════════
# GLOBE TERRESTRE ASCII ANIMÉ
# ═══════════════════════════════════════════════════════════════════════════════

GLOBE_FRAMES = [
    """
           _____
        .-'     `-.
      .'           `.
     /   .--.   .--.  \\
    |  /    \\ /    \\  |
    | |      |      | |
    |  \\    / \\    /  |
     \\   `--'   `--'  /
      `.           .'
        `-._____.-'
    """,
    """
           _____
        .-'     `-.
      .'   .--.    `.
     /   /    \\      \\
    |  |      |      |
    |  |      |      |
    |   \\    /       |
     \\   `--'       /
      `.           .'
        `-._____.-'
    """,
    """
           _____
        .-'  .--. `-.
      .'   /    \\    `.
     /   |      |      \\
    |    |      |      |
    |     \\    /       |
    |      `--'        |
     \\                 /
      `.             .'
        `-._______.-'
    """,
    """
           _____
        .-' .--.  `-.
      .'  /    \\     `.
     /   |      |      \\
    |    |      |      |
    |     \\    /       |
    |      `--'        |
     \\                 /
      `.             .'
        `-._______.-'
    """,
    """
           _____
        .-'  .--. `-.
      .'   /    \\    `.
     /   |      |      \\
    |    |      |      |
    |     \\    /       |
    |      `--'        |
     \\                 /
      `.             .'
        `-._______.-'
    """,
    """
           _____
        .-'     `-.
      .'   .--.    `.
     /   /    \\      \\
    |  |      |      |
    |  |      |      |
    |   \\    /       |
     \\   `--'       /
      `.           .'
        `-._____.-'
    """,
]

LOGO_TEXT = """
   ____            _              _    __      __   _      __          __
  / ___|___  _ __ | |_ ___  _ __ | |_  \\ \\    / /__| |__   \\ \\        / /
 | |   / _ \\| '_ \\| __/ _ \\| '_ \\| __|  \\ \\  / / _ \\ '_ \\   \\ \\  /\  / / 
 | |__| (_) | | | | || (_) | | | | |_    \\ \\/ /  __/ |_) |   \\ \\/  \\/ /  
  \\____\\___/|_| |_|\\__\\___/|_| |_|\\__|    \\__/ \\___|_.__/     \\__/\\__/   
"""


def print_logo():
    """Affiche le logo avec le globe terrestre animé"""
    os.system('cls' if os.name == 'nt' else 'clear')
    print(Fore.CYAN + LOGO_TEXT)
    print(Fore.YELLOW + "    « Développé par les hacker_tchadien »")
    print()
    print(Fore.GREEN + "    [🌍 Globe terrestre actif - Prêt à cloner]")
    print()


def animate_globe(duration=3):
    """Anime le globe terrestre en haut du logo"""
    start = time.time()
    frame_idx = 0
    while time.time() - start < duration:
        os.system('cls' if os.name == 'nt' else 'clear')
        print(Fore.CYAN + GLOBE_FRAMES[frame_idx % len(GLOBE_FRAMES)])
        print(Fore.CYAN + LOGO_TEXT)
        print(Fore.YELLOW + "    « Développé par les hacker_tchadien »")
        print()
        frame_idx += 1
        time.sleep(0.3)
    print_logo()


# ═══════════════════════════════════════════════════════════════════════════════
# CLASSE PRINCIPALE - CLONEUR DE SITE WEB
# ═══════════════════════════════════════════════════════════════════════════════

class ContreWeb:
    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.0'
        })
        self.cloned_urls = set()
        self.saved_files = []
        self.errors = []
        self.base_url = ""
        self.domain = ""
        self.output_dir = ""
        self.stats = {
            'html': 0, 'css': 0, 'js': 0, 'images': 0,
            'fonts': 0, 'other': 0, 'total_size': 0
        }

    def run(self):
        """Point d'entrée principal"""
        animate_globe(2)

        while True:
            choice = self.show_menu()
            if choice == '1':
                self.clone_website()
            elif choice == '2':
                self.clone_with_depth()
            elif choice == '3':
                self.extract_single_page()
            elif choice == '4':
                self.batch_clone()
            elif choice == '5':
                self.view_history()
            elif choice == '6':
                self.show_help()
            elif choice == '7':
                print(Fore.YELLOW + "\n[+] Au revoir ! 🌍")
                sys.exit(0)
            else:
                print(Fore.RED + "\n[!] Choix invalide.")
                input("\nAppuyez sur Entrée...")

    def show_menu(self):
        """Affiche le menu principal"""
        os.system('cls' if os.name == 'nt' else 'clear')
        print(Fore.CYAN + GLOBE_FRAMES[0])
        print(Fore.CYAN + "╔══════════════════════════════════════════════════════════════╗")
        print(Fore.CYAN + "║" + Fore.WHITE + "              🌍 CONTRE_WEB - Cloneur Web v2.0" + Fore.CYAN + "              ║")
        print(Fore.CYAN + "║" + Fore.YELLOW + "           Développé par les hacker_tchadien" + Fore.CYAN + "             ║")
        print(Fore.CYAN + "╠══════════════════════════════════════════════════════════════╣")
        print(Fore.CYAN + "║" + Fore.GREEN + "  [1]" + Fore.WHITE + " Cloner un site web complet" + Fore.CYAN + "                        ║")
        print(Fore.CYAN + "║" + Fore.GREEN + "  [2]" + Fore.WHITE + " Cloner avec profondeur personnalisée" + Fore.CYAN + "              ║")
        print(Fore.CYAN + "║" + Fore.GREEN + "  [3]" + Fore.WHITE + " Extraire une seule page" + Fore.CYAN + "                           ║")
        print(Fore.CYAN + "║" + Fore.GREEN + "  [4]" + Fore.WHITE + " Clonage par lot (fichier URLs)" + Fore.CYAN + "                    ║")
        print(Fore.CYAN + "║" + Fore.GREEN + "  [5]" + Fore.WHITE + " Historique des clones" + Fore.CYAN + "                             ║")
        print(Fore.CYAN + "║" + Fore.GREEN + "  [6]" + Fore.WHITE + " Aide" + Fore.CYAN + "                                              ║")
        print(Fore.CYAN + "║" + Fore.RED + "  [7]" + Fore.WHITE + " Quitter" + Fore.CYAN + "                                           ║")
        print(Fore.CYAN + "╚══════════════════════════════════════════════════════════════╝")
        print()
        return input(Fore.CYAN + "🌍 Choix : " + Fore.WHITE).strip()

    def clone_website(self):
        """Clone un site web complet"""
        print(Fore.CYAN + "\n" + "═" * 64)
        print(Fore.CYAN + "              🌍 CLONER UN SITE WEB COMPLET")
        print(Fore.CYAN + "═" * 64 + "\n")

        url = input(Fore.YELLOW + "URL du site (ex: https://example.com) : " + Fore.WHITE).strip()
        if not url:
            print(Fore.RED + "[!] URL requise.")
            return
        if not url.startswith(('http://', 'https://')):
            url = 'https://' + url

        self.base_url = url
        self.domain = urllib.parse.urlparse(url).netloc
        self.output_dir = f"cloned_{self.domain}_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
        os.makedirs(self.output_dir, exist_ok=True)

        print(Fore.GREEN + f"\n[+] Domaine : {self.domain}")
        print(Fore.GREEN + f"[+] Dossier de sortie : {self.output_dir}/")
        print(Fore.CYAN + "\n[+] Démarrage du clonage...\n")

        try:
            self._clone_page(url, 0, max_depth=2)
            self._generate_index()
            self._show_summary()
        except Exception as e:
            print(Fore.RED + f"\n[!] Erreur : {e}")

        input(Fore.CYAN + "\nAppuyez sur Entrée pour continuer...")

    def _clone_page(self, url, depth, max_depth):
        """Clone une page et ses ressources"""
        if url in self.cloned_urls or depth > max_depth:
            return
        self.cloned_urls.add(url)

        try:
            print(Fore.CYAN + f"  [{'🌍' if depth == 0 else '  '}] {'  ' * depth}📄 {url[:80]}...")
            resp = self.session.get(url, timeout=15)
            resp.raise_for_status()
            content = resp.text
            content_type = resp.headers.get('Content-Type', '')

            # Sauvegarder la page HTML
            parsed = urllib.parse.urlparse(url)
            path = parsed.path or '/'
            if path.endswith('/'):
                path += 'index.html'
            if not os.path.splitext(path)[1]:
                path += '.html'

            local_path = os.path.join(self.output_dir, parsed.netloc, path.lstrip('/'))
            os.makedirs(os.path.dirname(local_path), exist_ok=True)

            with open(local_path, 'w', encoding='utf-8') as f:
                f.write(content)
            self.saved_files.append(local_path)
            self.stats['html'] += 1
            self.stats['total_size'] += len(content)

            # Parser le HTML pour trouver les ressources
            if 'text/html' in content_type:
                soup = BeautifulSoup(content, 'html.parser')
                resources = []

                # CSS
                for tag in soup.find_all('link', rel='stylesheet'):
                    href = tag.get('href')
                    if href:
                        resources.append(('css', urllib.parse.urljoin(url, href)))

                # JS
                for tag in soup.find_all('script', src=True):
                    src = tag.get('src')
                    if src:
                        resources.append(('js', urllib.parse.urljoin(url, src)))

                # Images
                for tag in soup.find_all('img'):
                    src = tag.get('src')
                    if src:
                        resources.append(('image', urllib.parse.urljoin(url, src)))

                # Fonts
                for tag in soup.find_all('link'):
                    if tag.get('rel') == ['preload'] and tag.get('as') == 'font':
                        href = tag.get('href')
                        if href:
                            resources.append(('font', urllib.parse.urljoin(url, href)))

                # Inline CSS - extraire les URLs
                for style in soup.find_all('style'):
                    if style.string:
                        urls = re.findall(r'url\(["\']?([^"\')]+)["\']?\)', style.string)
                        for u in urls:
                            resources.append(('other', urllib.parse.urljoin(url, u)))

                # Télécharger les ressources
                for rtype, rurl in resources:
                    self._download_resource(rtype, rurl, url)

                # Liens internes
                if depth < max_depth:
                    for tag in soup.find_all('a', href=True):
                        href = tag.get('href')
                        if href:
                            full_url = urllib.parse.urljoin(url, href)
                            if self._is_same_domain(full_url):
                                self._clone_page(full_url, depth + 1, max_depth)

        except Exception as e:
            self.errors.append(f"{url}: {e}")

    def _download_resource(self, rtype, url, base_url):
        """Télécharge une ressource"""
        if url in self.cloned_urls:
            return
        self.cloned_urls.add(url)

        try:
            ext = os.path.splitext(urllib.parse.urlparse(url).path)[1] or {
                'css': '.css', 'js': '.js', 'image': '.png',
                'font': '.woff2', 'other': '.bin'
            }.get(rtype, '.bin')

            resp = self.session.get(url, timeout=15, stream=True)
            resp.raise_for_status()

            # Chemin local
            parsed = urllib.parse.urlparse(url)
            path = parsed.path or '/resource' + ext
            if path.endswith('/'):
                path += 'resource' + ext

            local_path = os.path.join(self.output_dir, parsed.netloc, path.lstrip('/'))
            os.makedirs(os.path.dirname(local_path), exist_ok=True)

            size = 0
            with open(local_path, 'wb') as f:
                for chunk in resp.iter_content(chunk_size=8192):
                    if chunk:
                        f.write(chunk)
                        size += len(chunk)

            self.saved_files.append(local_path)
            self.stats[rtype if rtype in self.stats else 'other'] += 1
            self.stats['total_size'] += size

            icon = {'css': '🎨', 'js': '⚡', 'image': '🖼️', 'font': '🔤'}.get(rtype, '📦')
            print(Fore.GREEN + f"    ✓ {icon} {os.path.basename(local_path)[:50]} ({self._human_size(size)})")

        except Exception as e:
            self.errors.append(f"{url}: {e}")

    def _is_same_domain(self, url):
        """Vérifie si l'URL appartient au même domaine"""
        return urllib.parse.urlparse(url).netloc == self.domain

    def _human_size(self, size):
        """Convertit la taille en format lisible"""
        for unit in ['B', 'KB', 'MB', 'GB']:
            if size < 1024:
                return f"{size:.1f} {unit}"
            size /= 1024
        return f"{size:.1f} TB"

    def _generate_index(self):
        """Génère une page index.html avec les statistiques"""
        index_path = os.path.join(self.output_dir, "_CONTRE_WEB_INFO.html")
        html = f"""<!DOCTYPE html>
<html lang="fr">
<head>
    <meta charset="UTF-8">
    <title>🌍 CONTRE_WEB - Clone Info</title>
    <style>
        body {{ font-family: 'Segoe UI', Arial, sans-serif; margin: 0; padding: 40px; background: #0a0a1a; color: #e0e0ff; }}
        .container {{ max-width: 900px; margin: 0 auto; }}
        h1 {{ color: #00d4ff; text-align: center; font-size: 2.5em; margin-bottom: 10px; }}
        .subtitle {{ text-align: center; color: #ffaa00; margin-bottom: 40px; }}
        .card {{ background: #12122a; border-radius: 12px; padding: 25px; margin-bottom: 20px; border: 1px solid #1e1e4a; }}
        .stat {{ display: flex; justify-content: space-between; padding: 10px 0; border-bottom: 1px solid #1e1e4a; }}
        .stat:last-child {{ border-bottom: none; }}
        .label {{ color: #8899cc; }}
        .value {{ color: #00ff88; font-weight: bold; }}
        .globe {{ text-align: center; font-size: 4em; margin: 20px 0; animation: spin 4s linear infinite; display: inline-block; }}
        @keyframes spin {{ from {{ transform: rotate(0deg); }} to {{ transform: rotate(360deg); }} }}
        .files {{ max-height: 300px; overflow-y: auto; background: #0d0d20; padding: 15px; border-radius: 8px; font-family: monospace; font-size: 0.85em; }}
        .files li {{ padding: 3px 0; color: #aabbdd; }}
        .success {{ color: #00ff88; }}
        .error {{ color: #ff4444; }}
        footer {{ text-align: center; margin-top: 40px; color: #5566aa; font-size: 0.9em; }}
    </style>
</head>
<body>
    <div class="container">
        <h1>🌍 CONTRE_WEB</h1>
        <p class="subtitle">Développé par les hacker_tchadien</p>
        <div style="text-align: center;"><span class="globe">🌍</span></div>

        <div class="card">
            <h2>📊 Statistiques du Clone</h2>
            <div class="stat"><span class="label">Domaine</span><span class="value">{self.domain}</span></div>
            <div class="stat"><span class="label">URL source</span><span class="value">{self.base_url}</span></div>
            <div class="stat"><span class="label">Date</span><span class="value">{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</span></div>
            <div class="stat"><span class="label">Pages HTML</span><span class="value">{self.stats['html']}</span></div>
            <div class="stat"><span class="label">Fichiers CSS</span><span class="value">{self.stats['css']}</span></div>
            <div class="stat"><span class="label">Fichiers JS</span><span class="value">{self.stats['js']}</span></div>
            <div class="stat"><span class="label">Images</span><span class="value">{self.stats['images']}</span></div>
            <div class="stat"><span class="label">Polices</span><span class="value">{self.stats['fonts']}</span></div>
            <div class="stat"><span class="label">Autres</span><span class="value">{self.stats['other']}</span></div>
            <div class="stat"><span class="label">Taille totale</span><span class="value">{self._human_size(self.stats['total_size'])}</span></div>
            <div class="stat"><span class="label">Fichiers sauvegardés</span><span class="value">{len(self.saved_files)}</span></div>
            <div class="stat"><span class="label">Erreurs</span><span class="value{' error' if self.errors else ' success'}">{len(self.errors)}</span></div>
        </div>

        <div class="card">
            <h2>📁 Fichiers Clonés</h2>
            <ul class="files">
                {''.join(f'<li>✓ {os.path.relpath(f, self.output_dir)}</li>' for f in self.saved_files[:100])}
                {f'<li>... et {len(self.saved_files) - 100} autres fichiers</li>' if len(self.saved_files) > 100 else ''}
            </ul>
        </div>

        <footer>
            <p>🌍 CONTRE_WEB v2.0 - Cloneur Web Complet</p>
            <p>Développé par les hacker_tchadien</p>
        </footer>
    </div>
</body>
</html>"""
        with open(index_path, 'w', encoding='utf-8') as f:
            f.write(html)
        print(Fore.GREEN + f"\n[+] Info page générée : {index_path}")

    def _show_summary(self):
        """Affiche le résumé du clonage"""
        print(Fore.CYAN + "\n" + "═" * 64)
        print(Fore.GREEN + "                    ✅ CLONAGE TERMINÉ")
        print(Fore.CYAN + "═" * 64)
        print(Fore.WHITE + f"\n  📁 Dossier : {self.output_dir}/")
        print(Fore.WHITE + f"  🌐 Domaine : {self.domain}")
        print(Fore.WHITE + f"  📄 HTML    : {self.stats['html']}")
        print(Fore.WHITE + f"  🎨 CSS     : {self.stats['css']}")
        print(Fore.WHITE + f"  ⚡ JS      : {self.stats['js']}")
        print(Fore.WHITE + f"  🖼️  Images : {self.stats['images']}")
        print(Fore.WHITE + f"  🔤 Fonts   : {self.stats['fonts']}")
        print(Fore.WHITE + f"  📦 Autres  : {self.stats['other']}")
        print(Fore.WHITE + f"  💾 Taille  : {self._human_size(self.stats['total_size'])}")
        print(Fore.WHITE + f"  ✅ Total   : {len(self.saved_files)} fichiers")
        if self.errors:
            print(Fore.RED + f"  ❌ Erreurs : {len(self.errors)}")
        print(Fore.CYAN + "═" * 64)

    def clone_with_depth(self):
        """Clone avec profondeur personnalisée"""
        print(Fore.CYAN + "\n" + "═" * 64)
        print(Fore.CYAN + "           🌍 CLONER AVEC PROFONDEUR")
        print(Fore.CYAN + "═" * 64 + "\n")

        url = input(Fore.YELLOW + "URL du site : " + Fore.WHITE).strip()
        if not url:
            return
        if not url.startswith(('http://', 'https://')):
            url = 'https://' + url

        depth = input(Fore.YELLOW + "Profondeur (1-5, défaut 2) : " + Fore.WHITE).strip()
        try:
            max_depth = int(depth) if depth else 2
            max_depth = max(1, min(5, max_depth))
        except ValueError:
            max_depth = 2

        threads = input(Fore.YELLOW + "Threads parallèles (défaut 5) : " + Fore.WHITE).strip()
        try:
            num_threads = int(threads) if threads else 5
        except ValueError:
            num_threads = 5

        self.base_url = url
        self.domain = urllib.parse.urlparse(url).netloc
        self.output_dir = f"cloned_{self.domain}_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
        os.makedirs(self.output_dir, exist_ok=True)

        print(Fore.GREEN + f"\n[+] Profondeur : {max_depth}")
        print(Fore.GREEN + f"[+] Threads : {num_threads}")
        print(Fore.CYAN + "\n[+] Démarrage...\n")

        self._clone_page(url, 0, max_depth)
        self._generate_index()
        self._show_summary()
        input(Fore.CYAN + "\nAppuyez sur Entrée...")

    def extract_single_page(self):
        """Extrait une seule page"""
        print(Fore.CYAN + "\n" + "═" * 64)
        print(Fore.CYAN + "           📄 EXTRAIRE UNE SEULE PAGE")
        print(Fore.CYAN + "═" * 64 + "\n")

        url = input(Fore.YELLOW + "URL de la page : " + Fore.WHITE).strip()
        if not url:
            return
        if not url.startswith(('http://', 'https://')):
            url = 'https://' + url

        output = input(Fore.YELLOW + "Nom du fichier de sortie (défaut: page.html) : " + Fore.WHITE).strip() or "page.html"

        try:
            print(Fore.CYAN + f"\n[+] Téléchargement de {url}...")
            resp = self.session.get(url, timeout=15)
            resp.raise_for_status()

            with open(output, 'w', encoding='utf-8') as f:
                f.write(resp.text)

            # Extraire les ressources
            soup = BeautifulSoup(resp.text, 'html.parser')
            css_files = [tag.get('href') for tag in soup.find_all('link', rel='stylesheet') if tag.get('href')]
            js_files = [tag.get('src') for tag in soup.find_all('script', src=True) if tag.get('src')]
            images = [tag.get('src') for tag in soup.find_all('img') if tag.get('src')]

            print(Fore.GREEN + f"\n[+] Page sauvegardée : {output}")
            print(Fore.GREEN + f"[+] Taille : {self._human_size(len(resp.text))}")
            print(Fore.CYAN + f"\n[+] Ressources trouvées :")
            print(Fore.WHITE + f"  🎨 CSS : {len(css_files)}")
            print(Fore.WHITE + f"  ⚡ JS  : {len(js_files)}")
            print(Fore.WHITE + f"  🖼️  Img : {len(images)}")

            # Sauvegarder les ressources
            save_res = input(Fore.YELLOW + "\nTélécharger les ressources ? (o/n) : " + Fore.WHITE).strip().lower()
            if save_res == 'o':
                res_dir = output.replace('.html', '_files')
                os.makedirs(res_dir, exist_ok=True)
                all_res = [('css', u) for u in css_files] + [('js', u) for u in js_files] + [('image', u) for u in images]
                for rtype, rurl in all_res:
                    full_url = urllib.parse.urljoin(url, rurl)
                    self._download_resource(rtype, full_url, url)

        except Exception as e:
            print(Fore.RED + f"\n[!] Erreur : {e}")

        input(Fore.CYAN + "\nAppuyez sur Entrée...")

    def batch_clone(self):
        """Clone par lot depuis un fichier"""
        print(Fore.CYAN + "\n" + "═" * 64)
        print(Fore.CYAN + "              📂 CLONAGE PAR LOT")
        print(Fore.CYAN + "═" * 64 + "\n")

        file_path = input(Fore.YELLOW + "Chemin du fichier URLs (une URL par ligne) : " + Fore.WHITE).strip()
        if not os.path.exists(file_path):
            print(Fore.RED + "[!] Fichier introuvable.")
            return

        with open(file_path, 'r') as f:
            urls = [line.strip() for line in f if line.strip()]

        print(Fore.GREEN + f"[+] {len(urls)} URLs trouvées.")

        for i, url in enumerate(urls, 1):
            print(Fore.CYAN + f"\n[{i}/{len(urls)}] Clonage de {url}...")
            self.cloned_urls = set()
            self.saved_files = []
            self.errors = []
            self.stats = {'html': 0, 'css': 0, 'js': 0, 'images': 0, 'fonts': 0, 'other': 0, 'total_size': 0}

            if not url.startswith(('http://', 'https://')):
                url = 'https://' + url

            self.base_url = url
            self.domain = urllib.parse.urlparse(url).netloc
            self.output_dir = f"cloned_{self.domain}_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
            os.makedirs(self.output_dir, exist_ok=True)

            try:
                self._clone_page(url, 0, 1)
                self._generate_index()
                print(Fore.GREEN + f"[+] Terminé : {len(self.saved_files)} fichiers")
            except Exception as e:
                print(Fore.RED + f"[!] Erreur : {e}")

        print(Fore.GREEN + f"\n[+] Clonage par lot terminé !")
        input(Fore.CYAN + "\nAppuyez sur Entrée...")

    def view_history(self):
        """Affiche l'historique des clones"""
        print(Fore.CYAN + "\n" + "═" * 64)
        print(Fore.CYAN + "              📜 HISTORIQUE DES CLONES")
        print(Fore.CYAN + "═" * 64 + "\n")

        cloned_dirs = [d for d in os.listdir('.') if d.startswith('cloned_') and os.path.isdir(d)]
        if not cloned_dirs:
            print(Fore.YELLOW + "[!] Aucun clone trouvé.")
        else:
            for i, d in enumerate(cloned_dirs, 1):
                parts = d.split('_')
                domain = '_'.join(parts[1:-2]) if len(parts) > 3 else parts[1]
                date_str = '_'.join(parts[-2:]) if len(parts) > 2 else ""
                size = sum(os.path.getsize(os.path.join(root, f)) for root, _, files in os.walk(d) for f in files)
                print(Fore.WHITE + f"  [{i}] {domain}")
                print(Fore.CYAN + f"      📁 {d}/")
                print(Fore.CYAN + f"      📅 {date_str}")
                print(Fore.CYAN + f"      💾 {self._human_size(size)}\n")

        input(Fore.CYAN + "\nAppuyez sur Entrée...")

    def show_help(self):
        """Affiche l'aide"""
        print(Fore.CYAN + """
╔══════════════════════════════════════════════════════════════╗
║                        🌍 AIDE CONTRE_WEB                    ║
╠══════════════════════════════════════════════════════════════╣
║                                                              ║
║  [1] Cloner un site web complet                              ║
║      → Télécharge tout le site (HTML, CSS, JS, images)      ║
║      → Profondeur par défaut : 2 niveaux de liens           ║
║                                                              ║
║  [2] Cloner avec profondeur personnalisée                    ║
║      → Choisissez la profondeur (1-5)                       ║
║      → Choisissez le nombre de threads parallèles           ║
║                                                              ║
║  [3] Extraire une seule page                                 ║
║      → Télécharge une page unique avec ses ressources       ║
║                                                              ║
║  [4] Clonage par lot                                         ║
║      → Fournissez un fichier texte avec une URL par ligne   ║
║                                                              ║
║  [5] Historique                                              ║
║      → Liste tous les clones précédents                     ║
║                                                              ║
╚══════════════════════════════════════════════════════════════╝

        Développé par les hacker_tchadien
        """)
        input(Fore.CYAN + "\nAppuyez sur Entrée...")


# ═══════════════════════════════════════════════════════════════════════════════
# POINT D'ENTRÉE
# ═══════════════════════════════════════════════════════════════════════════════

def main():
    try:
        app = ContreWeb()
        app.run()
    except KeyboardInterrupt:
        print(Fore.YELLOW + "\n\n[!] Interrompu par l'utilisateur. 🌍")
        sys.exit(0)
    except Exception as e:
        print(Fore.RED + f"\n[!] Erreur critique : {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
