import duckdb

# 1. Connexion à la base de données persistante
con = duckdb.connect('fusion.duckdb')

# 2. Création de la table directement depuis le CSV
# On utilise 'nullstr' pour gérer vos points '.' et 'all_varchar' pour la sécurité
query = """
CREATE OR REPLACE TABLE impots_data AS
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

);
"""

con.execute(query)

# 3. Vérification de l'ingestion
count = con.execute("SELECT COUNT(*) FROM impots_data").fetchone()[0]
print(f"Ingestion réussie ! {count} lignes importées dans la table 'impots_data'.")

# 4. Fermeture de la connexion
con.close()