import psycopg2
import os

class CloudStorageManager:
    def __init__(self):
        self.connection_string = os.getenv("DATABASE_URL")
        if not self.connection_string:
            raise ValueError("DATABASE_URL variable is missing inside environment configuration.")
        self.initialize_tables()

    def get_connection(self):
        return psycopg2.connect(self.connection_string)

    def initialize_tables(self):
        connection = self.get_connection()
        cursor = connection.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS exchange_orders (
                internal_id SERIAL PRIMARY KEY,
                order_id VARCHAR(50) UNIQUE NOT NULL,
                symbol VARCHAR(20) NOT NULL,
                side VARCHAR(10) NOT NULL,
                type VARCHAR(15) NOT NULL,
                executed_qty NUMERIC NOT NULL,
                avg_price NUMERIC NOT NULL,
                status VARCHAR(20) NOT NULL,
                timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        connection.commit()
        cursor.close()
        connection.close()

    def save_order(self, order_id: str, symbol: str, side: str, order_type: str, qty: float, price: float, status: str):
        connection = self.get_connection()
        cursor = connection.cursor()
        try:
            cursor.execute("""
                INSERT INTO exchange_orders (order_id, symbol, side, type, executed_qty, avg_price, status)
                VALUES (%s, %s, %s, %s, %s, %s, %s)
                ON CONFLICT (order_id) DO NOTHING
            """, (str(order_id), symbol, side, order_type, float(qty), float(price), status))
            connection.commit()
        except Exception as database_fault:
            print(f"[Database Error] Sync to cloud failed: {database_fault}")
        finally:
            cursor.close()
            connection.close()