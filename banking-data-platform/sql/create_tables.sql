CREATE TABLE raw_transactions (
    id SERIAL PRIMARY KEY,
    account_id INT,
    amount NUMERIC,
    merchant TEXT,
    timestamp TIMESTAMP
);