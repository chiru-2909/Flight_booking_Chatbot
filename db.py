import sqlite3, os
DB_PATH = os.path.join(os.path.dirname(__file__), "airline.db")

def init_db():
    con = sqlite3.connect(DB_PATH)
    cur = con.cursor()
    # basic tables
    cur.execute("""CREATE TABLE IF NOT EXISTS bookings(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        pnr TEXT UNIQUE,
        name TEXT,
        email TEXT,
        from_city TEXT,
        to_city TEXT,
        depart_date TEXT,
        return_date TEXT,
        passengers INTEGER,
        created_at TEXT
    )""")
    cur.execute("""CREATE TABLE IF NOT EXISTS flights(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        flight_no TEXT,
        from_city TEXT,
        to_city TEXT,
        depart_time TEXT,
        arrive_time TEXT,
        status TEXT
    )""")
    con.commit(); con.close()
    print("Database initialized at", DB_PATH)

if __name__ == "__main__":
    init_db()
