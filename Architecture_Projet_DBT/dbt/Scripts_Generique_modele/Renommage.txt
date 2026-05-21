WITH raw_source AS (
    SELECT * FROM {{ source('mon_application', 'ma_table_brute') }}
)

SELECT
    -- 1. Nettoyage et forçage des identifiants / clés
    TRIM(id_brut) AS id_technique,
    
    -- 2. Cast des dates (très important pour éviter les plantages)
    TRY_CAST(date_texte AS DATE) AS date_evenement,
    
    -- 3. Standardisation des chaînes (gestion des espaces, casses)
    UPPER(TRIM(code_statut)) AS code_statut,
    
    -- 4. Cast des données financières / numériques
    COALESCE(TRY_CAST(montant_string AS DECIMAL(18, 2)), 0.00) AS montant_valide,
    
    -- 5. Métadonnée d'audit (pour savoir quand la ligne a été traitée par dbt)
    CURRENT_TIMESTAMP() AS insere_le_at

FROM raw_source