import requests
from bs4 import BeautifulSoup

def crawler_digital_realty_villes():
    """
    Explore la page des localisations de Digital Realty pour lister toutes 
    les URLs des pages marchés/villes (ex: /data-centers/paris, /data-centers/london).
    """
    # URL globale de leurs implantations
    url_principale = "https://www.digitalrealty.com/data-centers"
    
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8",
        "Accept-Language": "fr-FR,fr;q=0.9,en;q=0.8"
    }
    
    try:
        response = requests.get(url_principale, headers=headers, timeout=15)
        if response.status_code != 200:
            print(f"[Crawler] Erreur de chargement : Code HTTP {response.status_code}")
            return []
            
        soup = BeautifulSoup(response.text, "html.parser")
        urls_marches = set()
        
        # Sur Digital Realty, les liens vers les villes contiennent souvent '/data-centers/'
        for lien in soup.find_all("a", href=True):
            href = lien["href"]
            
            # Filtre pour attraper les sous-pages de villes et éviter la page principale elle-même
            if "/data-centers/" in href and href != "/data-centers" and not href.endswith("/data-centers/"):
                # Gestion des liens relatifs
                url_complete = href if href.startswith("http") else f"https://www.digitalrealty.com{href}"
                urls_marches.add(url_complete)
                
        return list(urls_marches)

    except Exception as e:
        print(f"[Crawler] Une erreur est survenue lors du crawling : {e}")
        return []