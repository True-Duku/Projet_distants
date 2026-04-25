import duckdb

# 1. Connexion en MÉMOIRE (le fichier n'est pas créé sur le disque)
con = duckdb.connect(':memory:')

# 2. On exécute la transformation : Remplacer fusion_finale.csv par le nom du fichier voulu dans le FROM
#    Pas besoin de CREATE TABLE, on peut faire l'export directement depuis le SELECT
query = """
COPY (
    SELECT
        regexp_replace(
            CASE 
                WHEN idcom IS NULL OR idcom = '' 
                THEN dep || lpad(com, 3, '0')
                ELSE idcom
            END,
            '(?i)_x[0-9A-Fa-f]{4}_', ''
        ) AS idcom,
        
        regexp_replace(dep, '(?i)_x[0-9A-Fa-f]{4}_', '') AS dep,
        regexp_replace(com, '(?i)_x[0-9A-Fa-f]{4}_', '') AS com,
        regexp_replace(dir, '(?i)_x[0-9A-Fa-f]{4}_', '') AS dir,
        * EXCLUDE (idcom, dep, com, dir)
    FROM read_csv_auto(
        'fusion_finale.csv',
        delim=';',
        nullstr='.',
        all_varchar=true
    )
) TO 'nouveau-fichier.csv' (HEADER, DELIMITER ';');
"""

print("Transformation en cours en mémoire...")
con.execute(query)

# 3. Vérification rapide
print("Exportation terminée ! Le fichier 'nouveau-fichier.csv' est prêt.")

# 4. Fermeture (tout ce qui était en mémoire est supprimé automatiquement)
con.close()