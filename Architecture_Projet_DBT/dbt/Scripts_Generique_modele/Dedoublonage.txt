WITH data_numbered AS (
    SELECT
        code_geo,
        annee,
        montant,
        -- On crée un compteur par commune et par année, trié par la date de mise à jour décroissante
        ROW_NUMBER() OVER (
            PARTITION BY code_geo, annee 
            ORDER BY date_mise_a_jour DESC
        ) AS row_num
    FROM {{ ref('stg_communes_donnees') }}
)

SELECT
    code_geo,
    annee,
    montant
FROM data_numbered
-- On ne filtre que la première ligne (la plus récente ou la seule valide)
WHERE row_num = 1