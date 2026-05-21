SELECT
    code_geo,
    annee,
    -- On extrait des indicateurs en colonnes distinctes à partir d'une colonne de types
    SUM(CASE WHEN categorie_depense = 'Fonctionnement' THEN montant ELSE 0 END) AS total_fonctionnement,
    SUM(CASE WHEN categorie_depense = 'Investissement' THEN montant ELSE 0 END) AS total_investissement,
    SUM(CASE WHEN categorie_depense = 'Equipement' THEN montant ELSE 0 END) AS total_equipement
FROM {{ ref('int_budget_details') }}
GROUP BY code_geo, annee