SELECT
    md5(account_id || DATE(timestamp)::text) AS id,
    account_id,
    DATE(timestamp) AS date,
    SUM(amount) AS total_spent
FROM {{ ref('stg_transactions') }}
GROUP BY account_id, DATE(timestamp)