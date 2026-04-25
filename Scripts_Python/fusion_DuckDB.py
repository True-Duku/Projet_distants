import duckdb

# Connexion DuckDB (en mémoire)
con = duckdb.connect()

# 1. Configuration
dossier_source = 'csv/*.csv'
termes_recherches = ['B1', 'C1', 'E1', 'H1', 'B2', 'C2', 'E2', 'H2', 'B3', 'C3', 'E3', 'H3',
                     'B4', 'C4', 'E4', 'H4', 'B5', 'C5', 'E5', 'H5', 'DEP', 'DIR', 'COM']

# 2. Scanner les métadonnées pour identifier les colonnes
# On utilise filename=True pour que DuckDB puisse accéder au nom du fichier source
resultat_scan = con.execute(f"SELECT * FROM read_csv_auto('{dossier_source}', all_varchar=True, filename=True) LIMIT 0").description
noms_bruts = [col[0] for col in resultat_scan]

# 3. Filtrer les colonnes (on exclut 'filename' de la liste des colonnes brutes pour le traiter à part)
colonnes_filtrees = [
    f'"{nom}"' for nom in noms_bruts 
    if any(terme.lower() in nom.lower() for terme in termes_recherches) 
    and nom != 'filename'
]

# 4. Exécuter la fusion et l'exportation
if colonnes_filtrees:
    # On isole le nom de fichier (on enlève les dossiers avec regexp_extract)
    # Puis on cherche les 4 chiffres qui suivent immédiatement le premier '_'
    # Cette regex 'REI_(\d{4})' est plus précise car elle cherche le format 'REI_Année'
    liste_sql = "regexp_extract(filename, 'REI_(\\d{4})', 1) AS annee, " + ", ".join(colonnes_filtrees)
    
    query = f"""
        COPY (
            SELECT {liste_sql} 
            FROM read_csv_auto(
                '{dossier_source}', 
                all_varchar=True, 
                union_by_name=True, 
                filename=True,
                sample_size=-1
            )
        ) TO 'fusion_finale.csv' (HEADER, DELIMITER ';');
    """
    
    con.execute(query)
    print("Fusion terminée. Vérifie le fichier 'fusion_finale.csv'.")
else:
    print("Aucune colonne correspondante trouvée.")