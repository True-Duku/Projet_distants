# B13 = FNB commune montant net 
# E13 = FB commune montant net
# H13 = TH commune montant net
 
# B12 = FNB taux net
# E12 = FB taux net
# H12 = TH taux net
 
# B11 = FNB base nette
# E11 = FB base nette
# H11 = TH base nette 

# FNB = Foncier non bati - FB = Foncier bati - TH = Taxe habitation

import duckdb
from collections import defaultdict

# 1. Configuration et fonctions utilitaires
def to_snake_case(name):
    import re
    s1 = re.sub('(.)([A-Z][a-z]+)', r'\1_\2', name)
    s2 = re.sub('([a-z0-9])([A-Z])', r'\1_\2', s1).lower()
    return re.sub(r'[^a-z0-9]+', '_', s2).strip('_')

# Mapping spécifique pour vos colonnes cibles
mapping = {
    'B13': 'fnb_commune_montant_net',
    'E13': 'fb_commune_montant_net',
    'H13': 'th_commune_montant_net',
    'B12': 'fnb_taux_net',
    'E12': 'fb_taux_net',
    'H12': 'th_taux_net',
    'B11': 'fnb_base_nette',
    'E11': 'fb_base_nette',
    'H11': 'th_base_nette'
}

con = duckdb.connect()

# 2. Récupération des colonnes originales
cols_info = con.execute("DESCRIBE SELECT * FROM 'impots_fusion_rei.csv'").fetchall()
old_columns = [row[0] for row in cols_info]

# 3. Génération des noms uniques (snake_case + gestion doublons)
new_names = []
seen = defaultdict(int)
for col in old_columns:
    # On utilise le mapping si la colonne est présente, sinon on transforme en snake_case
    base_name = mapping.get(col, to_snake_case(col))
    if seen[base_name] > 0:
        new_name = f"{base_name}_{seen[base_name]}"
    else:
        new_name = base_name
    seen[base_name] += 1
    new_names.append(new_name)

# 4. Construction de la requête avec gestion des erreurs de lecture
select_clause = ", ".join([f'"{old}" AS {new}' for old, new in zip(old_columns, new_names)])

# On force 'all_varchar=true' et 'null_str' pour ignorer les erreurs de type
# Modifiez simplement la ligne avec nullstr dans votre script :
query = f"""
COPY (
    SELECT {select_clause} 
    FROM read_csv_auto('impots_fusion_rei.csv', 
                       delim=';', 
                       nullstr='.', 
                       all_varchar=true)
) 
TO 'fichier_transforme.csv' (HEADER, DELIMITER ';');
"""

con.execute(query)
print("Succès : Fichier exporté avec des noms de colonnes uniques et propres.")