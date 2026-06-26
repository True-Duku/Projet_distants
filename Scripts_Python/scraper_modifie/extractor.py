import re
from models import DataCenterProject


STATUS_PATTERNS = {
    "Operating": [
        r"opened",
        r"launched",
        r"operational"
    ],
    "Under Construction": [
        r"under construction",
        r"being built",
        r"construction"
    ],
    "Proposed": [
        r"plans to",
        r"proposed",
        r"announced"
    ],
    "Delayed": [
        r"delayed"
    ],
    "Blocked": [
        r"blocked"
    ]
}


def extract_fields(article: dict):

    text = article["body"]

    # Création d'une instance temporaire pour accumuler les champs
    project = DataCenterProject()

    # Gestion des clés alternatives (fallbacks) pour l'URL et les métadonnées d'articles
    project.article_url = article.get("url") or article.get("article_url")
    project.article_summary = article.get("summary") or article.get("article_summary")
    project.article_title = article.get("title") or article.get("article_title")
    project.article_date = article.get("date") or article.get("article_date")

    # Initialisation avec les métadonnées extraites en amont par le parser
    project.name = article.get("name")
    project.operator = article.get("operator")
    project.city = article.get("city")
    project.status = article.get("status")
    project.address = article.get("address")
    project.country = article.get("country")

    project.description = text[:600]

    # Enrichissement des données par l'application des expressions régulières (Regex)
    extract_power(text, project)
    extract_operator(text, article, project)
    extract_location(article, text, project)
    extract_status(text, project)
    extract_cooling(text, project)

    # --- CORRECTION DES ALERTES ET VALIDATIONS DE SÉRIALISATION (PYDANTIC V2) ---
    # 1. On extrait les données du dictionnaire interne en enlevant les valeurs None
    raw_data = {
        k: v for k, v in project.__dict__.items() 
        if not k.startswith('_') and v is not None
    }
    
    # 2. Normalisation du statut textuel pour correspondre exactement à l'Enum attendu (ex: 'Operating')
    if "status" in raw_data and isinstance(raw_data["status"], str):
        raw_data["status"] = raw_data["status"].strip().title()
        
    # 3. On retourne un nouvel objet instancié via le constructeur officiel.
    # Cela force Pydantic à convertir le texte brut en types complexes (HttpUrl, Enum, etc.)
    return DataCenterProject(**raw_data)


def extract_power(text, project):

    match = re.search(
        r"(\d+(?:\.\d+)?)\s?MW",
        text,
        re.IGNORECASE
    )

    if match:
        project.total_power_mw = float(match.group(1))


def extract_operator(text, article, project):
    title = article.get("title") or article.get("article_title") or ""

    patterns = [
        r"([A-Z][A-Za-z0-9& ]+?) acquires",
        r"([A-Z][A-Za-z0-9& ]+?) plans",
        r"([A-Z][A-Za-z0-9& ]+?) launches",
    ]

    for p in patterns:
        m = re.search(p, title)
        if m:
            project.operator = m.group(1).strip()
            return


def extract_location(article, text, project):
    title = article.get("title") or article.get("article_title") or ""

    pattern = (
        r"in ([A-Za-z\s]+), "
        r"([A-Za-z\s]+), for"
    )

    m = re.search(pattern, title)

    if m:
        project.city = m.group(1).strip()
        project.country = m.group(2).strip()


def extract_status(text, project):

    text_lower = text.lower()

    for status, patterns in STATUS_PATTERNS.items():
        for p in patterns:
            if re.search(p, text_lower):
                project.status = status
                return


def extract_cooling(text, project):
    pass