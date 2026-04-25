import pandas as pd
import re

def to_snake_case(name):
    # Convertit en minuscule et remplace espaces/tirets par underscore
    s = re.sub(r'[\s-]+', '_', name.lower())
    return re.sub(r'[^a-z0-9_]', '', s)

def clean_csv(input_file, output_file):
    # 1. Lecture forcée en VARCHAR pour éviter les erreurs de type (DuckDB/dbt)
    df = pd.read_csv(input_file, sep=';', dtype=str, encoding='cp1252')
    
    # 2. Vérification des doublons dans les noms de colonnes avant renommage
    if len(df.columns) != len(set(df.columns)):
        # Trouver les doublons pour aider l'utilisateur
        dupes = [col for col in df.columns if df.columns.tolist().count(col) > 1]
        raise ValueError(f"Doublons détectés dans les colonnes : {set(dupes)}. Corrige le fichier source.")

    # 3. Application du format snake_case
    df.columns = [to_snake_case(col) for col in df.columns]
    
    # 4. Sauvegarde
    df.to_csv(output_file, sep=';', index=False, encoding='utf-8')
    print(f"Succès : Fichier '{output_file}' généré.")

# Utilisation
clean_csv('impots_fusion_rei.csv', 'impots_fusion_rei_clean.csv')