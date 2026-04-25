import pandas as pd
import os

def convertir_excel_vers_csv(dossier_source, dossier_destination):
    # Créer le dossier de destination s'il n'existe pas
    if not os.path.exists(dossier_destination):
        os.makedirs(dossier_destination)

    # Parcourir les fichiers du dossier
    for fichier in os.listdir(dossier_source):
        if fichier.endswith((".xlsx", ".xls")):
            chemin_fichier = os.path.join(dossier_source, fichier)
            print(f"Traitement de : {fichier}")
            
            # Charger le fichier Excel
            excel_file = pd.ExcelFile(chemin_fichier)
            
            # Parcourir chaque onglet
            for nom_onglet in excel_file.sheet_names:
                df = pd.read_excel(excel_file, sheet_name=nom_onglet)
                
                # Créer un nom de fichier propre : NomFichier_NomOnglet.csv
                nom_base = os.path.splitext(fichier)[0]
                nom_csv = f"{nom_base}_{nom_onglet}.csv"
                chemin_csv = os.path.join(dossier_destination, nom_csv)
                
                # Sauvegarder en CSV
                df.to_csv(chemin_csv, index=False, sep=',', encoding='utf-8')
                print(f"  -> Exporté : {nom_csv}")

# Utilisation
dossier_xls = "xls"
dossier_sortie = "to_csv"

convertir_excel_vers_csv(dossier_xls, dossier_sortie)