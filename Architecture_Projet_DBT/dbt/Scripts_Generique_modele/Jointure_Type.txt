WITH source_A AS (
    -- 1. Tu isoles la première table
    -- 2. TRÈS IMPORTANT : Tu nettoies et tu AGRÈGES ici pour garantir l'unicité de ta clé
    SELECT 
        cle_unique,
        SUM(valeur) AS total_A
    FROM {{ ref('table_A') }}
    GROUP BY cle_unique
),

source_B AS (
    -- 1. Tu isoles la deuxième table
    -- 2. Tu AGRÈGES aussi ici pour être sûr qu'il n'y a pas de doublons sur la clé
    SELECT 
        cle_unique,
        SUM(valeur) AS total_B
    FROM {{ ref('table_B') }}
    GROUP BY cle_unique
)

-- 3. Tu lances l'assemblage final sécurisé
SELECT
    a.cle_unique,
    a.total_A,
    COALESCE(b.total_B, 0) AS total_B -- Tu gères proprement l'absence de données
FROM source_A AS a
LEFT JOIN source_B AS b
    ON a.cle_unique = b.cle_unique