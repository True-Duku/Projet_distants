import requests
from bs4 import BeautifulSoup

def parse_page_ville_digital(url_ville: str) -> list:
    """
    Parse la page d'un marché Digital Realty et extrait proprement les datacenters.
    """
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
        "Accept-Language": "fr-FR,fr;q=0.9,en;q=0.8"
    }
    
    try:
        response = requests.get(url_ville, headers=headers, timeout=15)
        if response.status_code != 200:
            print(f"[Parser] Impossible de charger {url_ville} (Code HTTP {response.status_code})")
            return []
            
        soup = BeautifulSoup(response.text, "html.parser")
        datacenters_trouves = []
        
        # Déduction de la ville depuis l'URL (ex: chicago -> Chicago)
        nom_ville = url_ville.split("/")[-1].replace("-", " ").title()
        
        # On cible les balises h3, h4 et h5 qui contiennent les noms et adresses des infrastructures
        elements_potentiels = soup.find_all(["h3", "h4", "h5", "div", "p"])
        noms_traites = set()

        for elem in elements_potentiels:
            text_brut = elem.get_text(" ", strip=True)
            text_clean = " ".join(text_brut.split())
            
            # Si le texte contient le nom de la ville (ex: Chicago CH1) et fait une taille raisonnable
            if nom_ville.lower() in text_clean.lower() and len(text_clean) < 100:
                
                if text_clean in noms_traites:
                    continue
                noms_traites.add(text_clean)
                
                # Extraction du nom court (on prend ce qui est avant l'adresse si possible, ou les 30 premiers caractères)
                # ex: "Chicago CH1 2200 Busse Road" -> "Chicago CH1"
                nom_elements = text_clean.split(" ")
                nom_dc = text_clean
                if len(nom_elements) >= 2:
                    nom_dc = " ".join(nom_elements[:2]) # Capture "Chicago CH1" ou "Chicago ORD10"
                
                # Le dictionnaire envoyé à l'extractor doit contenir absolument TOUTES les clés de base
                # pour que le modèle Pydantic ne renvoie pas un objet vide ou incomplet.
                datacenter_data = {
                    "name": nom_dc,
                    "title": nom_dc,
                    "operator": "Digital Realty",
                    "status": "Operating",
                    "city": nom_ville,
                    "address": text_clean, # On met la ligne complète (nom + adresse) dans l'adresse
                    "description": text_clean,
                    "body": text_clean,    # Donné à extractor.py pour chercher la puissance/surface en Regex
                    "article_url": url_ville,
                    "article_title": nom_dc,
                    "article_summary": text_clean
                }
                datacenters_trouves.append(datacenter_data)
                
        return datacenters_trouves

    except Exception as e:
        print(f"[Parser] Erreur lors du traitement de la page {url_ville} : {e}")
        return []