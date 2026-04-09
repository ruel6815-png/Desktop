import sqlite3
import os

def init_db():
    os.makedirs('instance', exist_ok=True)
    db_path = 'instance/database.db'
    if os.path.exists(db_path):
        print("Database already exists at instance/database.db")
    else:
        conn = sqlite3.connect(db_path)
        with open('database/schema.sql', 'r', encoding='utf-8') as f:
            schema = f.read()
        conn.executescript(schema)
        conn.commit()
        conn.close()
        print("Database initialized successfully.")

if __name__ == '__main__':
    init_db()
