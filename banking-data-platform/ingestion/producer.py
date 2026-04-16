from faker import Faker
import random
import time
import psycopg2

def generate_random_data(num_records):
    fake = Faker()
    data = []
    for _ in range(num_records):
        record = {
            'account_id': random.randint(1, 1000),
            'amount': round(random.uniform(10, 60000), 2),
            'merchant': fake.company(),
            'timestamp': fake.date_time_this_year()
        }
        data.append(record)
    return data

def insert_data_to_db():
    conn = psycopg2.connect(
        host="localhost",
        database="banking",
        user="user",
        password="password"
        )
    cur = conn.cursor()
    data = generate_random_data(1)
    for record in data:
        cur.execute(
            "INSERT INTO raw_transactions (account_id, amount, merchant, timestamp) VALUES (%s, %s, %s, %s)",
            (record['account_id'], record['amount'], record['merchant'], record['timestamp'])
        )
    conn.commit()
    cur.close()
    print("Inserted:", data)
    conn.close()



if __name__ == "__main__":    
    while True:
        insert_data_to_db()
        time.sleep(5)  # Sleep for 5 seconds before inserting the next record