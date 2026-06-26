import pandas as pd

# Import des nouvelles fonctions spécifiques à Digital Realty
from crawler import crawler_digital_realty_villes
from parser import parse_page_ville_digital
from extractor import extract_fields  # Reste identique, tes Regex feront le travail !

def run():
    print("--- DÉMARRAGE DU PIPELINE DIGITAL REALTY ---")
    
    # Étape 1 : Le crawler récupère les URL des marchés/villes
    urls_villes = crawler_digital_realty_villes()
    print(f"{len(urls_villes)} marchés trouvés sur Digital Realty.\n")

    results = []

    # Étape 2 : On boucle sur les premières villes pour tester
    for url in urls_villes[:3]:
        try:
            print(f"Analyse du marché : {url}")

            # Le parser récupère la liste des datacenters
            liste_datacenters = parse_page_ville_digital(url)
            print(f"-> {len(liste_datacenters)} datacenters trouvés ici.")

            # Étape 3 : Extraction via Regex et validation Pydantic
            for dc_data in liste_datacenters:
                project = extract_fields(dc_data)
                results.append(project.dict())

        except Exception as e:
            print(f"❌ Échec du traitement pour l'URL : {url}")
            print(f"Erreur : {e}")
            print("-" * 30)

    # Étape 4 : Conversion en DataFrame
    return pd.DataFrame(results)

if __name__ == "__main__":
    df_digital = run()

    print("\n--- APERÇU DES DONNÉES EXTRAITES ---")
    if not df_digital.empty and "name" in df_digital.columns:
        print(df_digital[["name", "operator", "status", "city"]].head())
    else:
        print("Aucune donnée extraite ou colonnes manquantes.")

    # Étape 5 : Exportation CSV
    nom_fichier = "digital_realty_buildings.csv"
    df_digital.to_csv(nom_fichier, index=False)
    print(f"\n✅ Succès ! Fichier sauvegardé sous le nom : {nom_fichier}")