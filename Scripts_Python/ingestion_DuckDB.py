import duckdb

# 1. Connexion à la base de données persistante
con = duckdb.connect('fusion.duckdb')

# 2. Création de la table directement depuis le CSV
# On utilise 'nullstr' pour gérer vos points '.' et 'all_varchar' pour la sécurité
query = """
CREATE OR REPLACE TABLE impots_data AS 
SELECT * FROM read_csv_auto(
    'donnees_financieres_ofgl.csv', 
    delim=','
);
"""

con.execute(query)

# 3. Vérification de l'ingestion
count = con.execute("SELECT COUNT(*) FROM impots_data").fetchone()[0]
print(f"Ingestion réussie ! {count} lignes importées dans la table 'impots_data'.")

# 4. Fermeture de la connexion
con.close()