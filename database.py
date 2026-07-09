import sqlite3

DB_NAME = "library.db"

def get_connection():
    """Returns a connection to the SQLite database."""
    return sqlite3.connect(DB_NAME)

def initialize_db():
    """Sets up the required tables for the application."""
    conn = get_connection()
    cursor = conn.cursor()

    # Create Users table (for login)
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            username TEXT PRIMARY KEY,
            password TEXT NOT NULL
        )
    ''')

    # Create Books table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS books (
            book_id TEXT PRIMARY KEY,
            title TEXT NOT NULL,
            author TEXT NOT NULL,
            category TEXT NOT NULL,
            quantity INTEGER NOT NULL
        )
    ''')

    # Create Issued Books table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS issued_books (
            student_id TEXT NOT NULL,
            book_id TEXT NOT NULL,
            issue_date TEXT NOT NULL,
            due_date TEXT NOT NULL,
            FOREIGN KEY (book_id) REFERENCES books (book_id)
        )
    ''')

    # Insert a default admin user if it doesn't already exist
    cursor.execute("INSERT OR IGNORE INTO users (username, password) VALUES ('admin', 'admin123')")

    conn.commit()
    conn.close()