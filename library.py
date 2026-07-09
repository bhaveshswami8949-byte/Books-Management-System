import sqlite3
from datetime import datetime, timedelta
import database

def add_book():
    print("\n--- Add Book ---")
    book_id = input("Enter Book ID: ")
    title = input("Enter Title: ")
    author = input("Enter Author: ")
    category = input("Enter Category: ")
    
    try:
        quantity = int(input("Enter Quantity: "))
    except ValueError:
        print("❌ Error: Quantity must be a valid number.")
        return

    conn = database.get_connection()
    cursor = conn.cursor()

    try:
        cursor.execute("INSERT INTO books VALUES (?, ?, ?, ?, ?)", 
                       (book_id, title, author, category, quantity))
        conn.commit()
        print("✅ Book Added Successfully")
    except sqlite3.IntegrityError:
        print("❌ Error: Book ID already exists.")
    finally:
        conn.close()


def issue_book():
    print("\n--- Issue Book ---")
    student_id = input("Enter Student ID: ")
    book_id = input("Enter Book ID: ")

    conn = database.get_connection()
    cursor = conn.cursor()

    # Check if book exists and is available
    cursor.execute("SELECT quantity FROM books WHERE book_id = ?", (book_id,))
    result = cursor.fetchone()

    if not result or result[0] <= 0:
        print("❌ Book Not Available")
        conn.close()
        return

    issue_date_str = input("Enter Issue Date (YYYY-MM-DD): ")
    try:
        issue_date = datetime.strptime(issue_date_str, "%Y-%m-%d")
    except ValueError:
        print("❌ Invalid date format. Please use YYYY-MM-DD.")
        conn.close()
        return

    # Calculate Due Date (Issue Date + 14 Days)
    due_date = issue_date + timedelta(days=14)
    due_date_str = due_date.strftime("%Y-%m-%d")

    # Save Issue Record and Reduce Quantity
    cursor.execute("INSERT INTO issued_books VALUES (?, ?, ?, ?)", 
                   (student_id, book_id, issue_date_str, due_date_str))
    cursor.execute("UPDATE books SET quantity = quantity - 1 WHERE book_id = ?", (book_id,))

    conn.commit()
    print(f"✅ Book Issued Successfully. Due Date is: {due_date_str}")
    conn.close()


def return_book():
    print("\n--- Return Book ---")
    student_id = input("Enter Student ID: ")
    book_id = input("Enter Book ID: ")

    conn = database.get_connection()
    cursor = conn.cursor()

    # Find Issue Record
    cursor.execute("SELECT due_date FROM issued_books WHERE student_id = ? AND book_id = ?", (student_id, book_id))
    result = cursor.fetchone()

    if not result:
        print("❌ Record Not Found")
        conn.close()
        return

    due_date_str = result[0]
    due_date = datetime.strptime(due_date_str, "%Y-%m-%d")

    return_date_str = input("Enter Return Date (YYYY-MM-DD): ")
    try:
        return_date = datetime.strptime(return_date_str, "%Y-%m-%d")
    except ValueError:
        print("❌ Invalid date format. Please use YYYY-MM-DD.")
        conn.close()
        return

    # Check if return date is greater than due date
    if return_date > due_date:
        late_days = (return_date - due_date).days
        fine = late_days * 5
        print(f"⚠️ Book returned late. Late Days: {late_days}")
        print(f"💸 Fine: ₹{fine}")
    else:
        print("✅ Fine = ₹0")

    # Update Database: Increase quantity and delete issue record
    cursor.execute("UPDATE books SET quantity = quantity + 1 WHERE book_id = ?", (book_id,))
    cursor.execute("DELETE FROM issued_books WHERE student_id = ? AND book_id = ?", (student_id, book_id))

    conn.commit()
    print("✅ Book Returned Successfully")
    conn.close()


def search_book():
    print("\n--- Search Book ---")
    query = input("Enter Book Name or ID: ")

    conn = database.get_connection()
    cursor = conn.cursor()

    # Search for exactly the ID, or a partial match on the title
    cursor.execute("SELECT * FROM books WHERE book_id = ? OR title LIKE ?", (query, f"%{query}%"))
    results = cursor.fetchall()

    if not results:
        print("❌ Book Not Found")
    else:
        print("\n--- Book Information ---")
        for row in results:
            print(f"ID: {row[0]} | Title: {row[1]} | Author: {row[2]} | Category: {row[3]} | Qty: {row[4]}")

    conn.close()


def view_books():
    print("\n--- View All Books ---")
    conn = database.get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM books")
    results = cursor.fetchall()

    if not results:
        print("No books currently exist in the database.")
    else:
        for row in results:
            print(f"ID: {row[0]} | Title: {row[1]} | Author: {row[2]} | Category: {row[3]} | Qty: {row[4]}")

    conn.close()