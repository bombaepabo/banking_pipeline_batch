SELECT
    account_id,
    amount,
    merchant,
    timestamp,
    CASE WHEN amount > 50000 THEN TRUE ELSE FALSE END AS is_suspicious
FROM raw_transactions