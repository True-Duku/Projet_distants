import pandas as pd
import os
import warnings

# 1. Nettoyage de la console (on ignore les alertes de style Excel)
warnings.filterwarnings("ignore", category=UserWarning, module="openpyxl")

# 2. Configuration
DOSSIER_SOURCE = 'xls'
FICHIER_SORTIE = 'resultat.txt'
# Liste des étiquettes à chercher
MOTS_CLES = ['B1', 'C1', 'E1', 'H1', 'B2', 'C2', 'E2', 'H2', 'B3', 'C3', 'E3', 'H3',
             'B4', 'C4', 'E4', 'H4', 'B5', 'C5', 'E5', 'H5','DEP', 'DIR', 'COM', 'IDCOM', 'INSEE']

def scanner_donnees():
    # Vérification de l'existence du dossier
    if not os.path.exists(DOSSIER_SOURCE):
        print(f"Erreur : Le dossier '{DOSSIER_SOURCE}' est introuvable à la racine.")
        return

    # Liste des fichiers Excel
    fichiers = [f for f in os.listdir(DOSSIER_SOURCE) if f.endswith(('.xlsx', '.xls'))]
    
    if not fichiers:
        print("Aucun fichier Excel trouvé dans le dossier /xls.")
        return

    print(f"Analyse de {len(fichiers)} fichiers en cours...")

    with open(FICHIER_SORTIE, 'w', encoding='utf-8') as f_txt:
        f_txt.write("RAPPORT D'ANALYSE DES COLONNES (RECHERCHE PARTIELLE)\n")
        f_txt.write("=" * 60 + "\n\n")

        for nom_fichier in fichiers:
            chemin_complet = os.path.join(DOSSIER_SOURCE, nom_fichier)
            
            try:
                # Ouverture du classeur sans charger les données
                xls = pd.ExcelFile(chemin_complet)
                
                # On compile toutes les colonnes de TOUS les onglets pour ce fichier
                toutes_les_colonnes_trouvees = set()
                
                for feuille in xls.sheet_names:
                    # On lit uniquement la ligne d'en-tête
                    # Si tes titres ne sont pas sur la 1ère ligne, change header=0 par header=1, etc.
                    df_header = pd.read_excel(xls, sheet_name=feuille, nrows=0, header=0)
                    
                    # Nettoyage : on met tout en MAJUSCULES et on enlève les espaces
                    noms_cols = [str(c).strip().upper() for c in df_header.columns]
                    toutes_les_colonnes_trouvees.update(noms_cols)

                # --- Logique de détection flexible ---
                resultats_ligne = []
                for mot in MOTS_CLES:
                    # On cherche si 'mot' est contenu dans l'une des colonnes trouvées
                    # Exemple : "FB" sera trouvé dans "TOTAL_FB_HT"
                    existe = any(mot in col for col in toutes_les_colonnes_trouvees)
                    
                    statut = "OUI" if existe else "NON"
                    resultats_ligne.append(f"{mot}: {statut}")

                # Formatage de la ligne finale
                ligne_rapport = f"{nom_fichier} - " + " - ".join(resultats_ligne)
                f_txt.write(ligne_rapport + "\n")
                print(f"Vérifié : {nom_fichier}")

            except Exception as e:
                f_txt.write(f"{nom_fichier} - ERREUR : {str(e)}\n")
                print(f"Erreur sur {nom_fichier} : {e}")

    print(f"\nTerminé ! Le fichier '{FICHIER_SORTIE}' a été mis à jour.")

if __name__ == "__main__":
    scanner_donnees()