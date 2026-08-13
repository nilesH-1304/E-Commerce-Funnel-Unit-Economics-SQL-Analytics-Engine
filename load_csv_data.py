import pymysql
import pandas as pd

# 1. Read CSV File
df = pd.read_csv('user_events.csv')

# Handle NaNs in amount column for SQL compatibility
df['amount'] = df['amount'].fillna(0.0)

# Convert event_date to string format if needed
df['event_date'] = pd.to_datetime(df['event_date']).dt.strftime('%Y-%m-%d %H:%M:%S')

# 2. Connect to XAMPP MySQL Database
connection = pymysql.connect(
    host='localhost',
    user='root',       # Default XAMPP username
    password='',       # Default XAMPP password is blank
    database='ecommerce_analytics'
)

cursor = connection.cursor()

# 3. Create Table for Real YouTube Dataset
cursor.execute("DROP TABLE IF EXISTS raw_user_events;")
cursor.execute("""
CREATE TABLE raw_user_events (
    event_id INT PRIMARY KEY,
    user_id INT,
    event_type VARCHAR(50),
    event_date DATETIME,
    product_id INT,
    amount DECIMAL(10, 2),
    traffic_source VARCHAR(50)
);
""")

# 4. Insert Records into MySQL
records = df[['event_id', 'user_id', 'event_type', 'event_date', 'product_id', 'amount', 'traffic_source']].values.tolist()

insert_query = """
INSERT INTO raw_user_events (event_id, user_id, event_type, event_date, product_id, amount, traffic_source)
VALUES (%s, %s, %s, %s, %s, %s, %s)
"""

cursor.executemany(insert_query, records)
connection.commit()

print(f"Successfully loaded {len(records)} records from user_events.csv into MySQL!")

cursor.close()
connection.close()