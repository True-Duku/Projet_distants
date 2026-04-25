import pandas as pd
import re

# 1. Chargement du CSV
# On utilise dtype=str pour tout traiter en texte (évite les suppressions de zéros au début des codes postaux/communes)
# na_values='.' transforme les points en vrais NaN (vides) pour Pandas
print("Chargement du fichier...")
df = pd.read_csv('fusion_finale.csv', sep=';', na_values='.', dtype=str)

# 2. NORMALISATION DES COLONNES (Correction du KeyError)
# On enlève les espaces invisibles et on met tout en minuscule
df.columns = df.columns.str.strip().str.lower()
print(f"Colonnes détectées : {df.columns.tolist()}")

# 3. Définition du pattern Regex pour les extensions bizarres (_x0020_, etc.)
pattern = r'_x[0-9A-Fa-f]{4}_'

# 4. Nettoyage des colonnes cibles
target_cols = ['dep', 'com', 'dir']
for col in target_cols:
    if col in df.columns:
        print(f"Nettoyage de la colonne : {col}")
        df[col] = df[col].str.replace(pattern, '', regex=True, flags=re.IGNORECASE)
    else:
        print(f"Attention : La colonne '{col}' est introuvable dans le fichier.")

# 5. RECONSTRUCTION DE IDCOM (L'équivalent du CASE WHEN / LPAD)
if 'idcom' in df.columns and 'dep' in df.columns and 'com' in df.columns:
    print("Reconstruction des idcom manquants...")
    
    # On crée un masque pour identifier les idcom vides ou nuls
    mask = df['idcom'].isna() | (df['idcom'].str.strip() == '')
    
    # Pour ces lignes, on fait : dep + com (rempli à 3 chiffres avec des 0)
    # .str.zfill(3) est l'équivalent de lpad(..., 3, '0')
    df.loc[mask, 'idcom'] = df.loc[mask, 'dep'] + df.loc[mask, 'com'].str.zfill(3)
    
    # Nettoyage final du idcom au cas où il contenait aussi des codes _x..._
    df['idcom'] = df['idcom'].str.replace(pattern, '', regex=True, flags=re.IGNORECASE)

# 6. EXPORTATION
output_file = 'nouveau-nom_du_fichier.csv'
df.to_csv(output_file, sep=';', index=False, na_rep='.')

print("-" * 30)
print(f"SUCCÈS : Le fichier '{output_file}' a été généré.")
print(f"Total lignes traitées : {len(df)}")