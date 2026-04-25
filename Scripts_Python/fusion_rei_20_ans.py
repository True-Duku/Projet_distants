import pandas as pd
import os
import re
import warnings

# Désactiver les avertissements de performance et de style
warnings.filterwarnings("ignore", category=UserWarning, module="openpyxl")
warnings.filterwarnings("ignore", category=pd.errors.PerformanceWarning)

DOSSIER_SOURCE = 'xls'
# On change l'extension en .csv
FICHIER_FINAL_CSV = 'fusion_REI_30_ans_complet.csv'

# Liste de 9 tags (les 4 de base + tes 5 nouveaux)
TAGS = ['DEP', 'DIR', 'COM', 'B11', 'E11', 'H11', 'B12', 'E12', 'H12', 'B13', 'E13', 'H13']

def extraire_annee(nom_fichier):
    match = re.search(r'\d{4}', nom_fichier)
    return match.group(0) if match else "0000"

def fusion_vers_csv():
    fichiers = [f for f in os.listdir(DOSSIER_SOURCE) if f.endswith(('.xlsx', '.xls'))]
    all_chunks = []

    print(f"Lancement de la fusion vers CSV sur {len(fichiers)} fichiers...")

    for nom_fichier in fichiers:
        annee = extraire_annee(nom_fichier)
        chemin = os.path.join(DOSSIER_SOURCE, nom_fichier)
        
        try:
            xls = pd.ExcelFile(chemin)
            print(f"-> Traitement : {nom_fichier} ({annee})")
            
            for nom_onglet in xls.sheet_names:
                # 1. Lecture ultra-rapide des noms de colonnes
                df_cols = pd.read_excel(xls, sheet_name=nom_onglet, nrows=0)
                
                # 2. Identification des colonnes pertinentes
                # On cherche les taxes (TAGS) et les identifiants (Commune, etc.)
                cols_taxe = [c for c in df_cols.columns if any(t.upper() in str(c).upper() for t in TAGS)]
                cols_id = [c for c in df_cols.columns if any(x in str(c).upper() for x in ['COM', 'DEP', 'INSEE', 'LIBELLE'])]
                
                colonnes_a_charger = list(set(cols_id + cols_taxe))

                if cols_taxe: # On n'importe que si l'onglet contient au moins une de nos taxes
                    # 3. Chargement des données
                    df = pd.read_excel(xls, sheet_name=nom_onglet, usecols=colonnes_a_charger)
                    
                    # 4. Ajout du contexte sans fragmenter la mémoire
                    df_ctx = pd.DataFrame({
                        'ANNEE_REI': [annee] * len(df),
                        'NOM_ONGLET': [nom_onglet] * len(df),
                        'NOM_FICHIER': [nom_fichier] * len(df)
                    }, index=df.index)
                    
                    # Fusion horizontale des infos de contexte avec les données
                    chunk_complet = pd.concat([df_ctx, df], axis=1)
                    all_chunks.append(chunk_complet)
                    
            # Nettoyage de la mémoire après chaque fichier
            del xls

        except Exception as e:
            print(f"   !!! Erreur sur {nom_fichier} : {e}")
            continue

    if all_chunks:
        print("\nAssemblage final et conversion en CSV...")
        # Fusion de tous les morceaux
        df_total = pd.concat(all_chunks, axis=0, ignore_index=True, sort=False)
        
        # Sauvegarde en CSV
        # sep=';' est idéal pour les réglages français
        # encoding='utf-8-sig' assure la lecture des accents dans Excel et Python
        df_total.to_csv(FICHIER_FINAL_CSV, index=False, sep=';', encoding='utf-8-sig')
        
        print("-" * 50)
        print(f"SUCCÈS ! Le fichier CSV a été généré : {FICHIER_FINAL_CSV}")
        print(f"Nombre total de lignes : {len(df_total)}")
        print("-" * 50)
    else:
        print("Aucune donnée n'a été trouvée.")

if __name__ == "__main__":
    fusion_vers_csv()