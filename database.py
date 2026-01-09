import sqlite3
DB_NAME="quotes.db"
def get_conection():
    return sqlite3.connect(DB_NAME)
def create_table():
    conn=get_connection()
    cursor=conn.cursor()
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS quotes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            text TEXT UNIQUE,
            author TEXT,
            tags TEXT)
            """)
    conn.commit()
    conn.close()
def insert_quote(text,author,tags):
    conn=get_connection()
    cursor=conn.cursor()
    try:
        cursor.execute(
            "INSERT INTO quotes(text,author,tags) VALUES(?,?,?)",(text,author,tags)

        )
        conn.commit()
    finally:
        conn.close()
    