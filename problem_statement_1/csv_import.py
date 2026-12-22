import csv
import sqlite3

DB_NAME = "users.db"


def init_db():
    with sqlite3.connect(DB_NAME) as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT NOT NULL UNIQUE
            )""")


def import_csv(path="users.csv"):
    """CSV se users insert karta hai. (inserted, skipped) return karta hai."""
    inserted, skipped = 0, 0
    with open(path, newline="", encoding="utf-8") as f, sqlite3.connect(DB_NAME) as conn:
        for row in csv.DictReader(f):
            try:
                conn.execute("INSERT INTO users (name, email) VALUES (?, ?)",
                             (row["name"].strip(), row["email"].strip()))
                inserted += 1
            except sqlite3.IntegrityError:      # duplicate email
                skipped += 1
    return inserted, skipped


def get_users():
    with sqlite3.connect(DB_NAME) as conn:
        return conn.execute("SELECT id, name, email FROM users").fetchall()


if __name__ == "__main__":
    init_db()
    ins, skip = import_csv()
    print(f"Inserted: {ins}, Skipped duplicates: {skip}\n")
    for row in get_users():
        print(row)