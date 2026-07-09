import sys
import database
import library

def login():
    """Handles user authentication."""
    print("\n" + "="*30)
    print("      LIBRARY LOGIN SYSTEM     ")
    print("="*30)
    
    username = input("Username: ")
    password = input("Password: ")

    conn = database.get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM users WHERE username = ? AND password = ?", (username, password))
    user = cursor.fetchone()
    conn.close()

    if user:
        return True
    else:
        print("❌ Invalid Login")
        return False

def dashboard():
    """Displays the main menu and triggers corresponding logic."""
    while True:
        print("\n" + "="*30)
        print("         MAIN DASHBOARD        ")
        print("="*30)
        print("1. Add Book")
        print("2. Issue Book")
        print("3. Return Book")
        print("4. Search Book")
        print("5. View Books")
        print("6. Logout")
        print("="*30)

        choice = input("User Selects an Option (1-6): ").strip()

        if choice == '1':
            library.add_book()
        elif choice == '2':
            library.issue_book()
        elif choice == '3':
            library.return_book()
        elif choice == '4':
            library.search_book()
        elif choice == '5':
            library.view_books()
        elif choice == '6':
            print("Logging out...")
            break
        else:
            print("❌ Invalid choice. Please enter a number between 1 and 6.")

def main():
    """The main application loop."""
    # Initialize the database on startup
    database.initialize_db()

    while True:
        # Loop login screen until successful
        if login():
            # Open Dashboard
            dashboard()
            
            # Post-Logout sequence
            close_app = input("\nClose Application? (yes/no): ").strip().lower()
            if close_app in ['yes', 'y']:
                print("Closing Application. Goodbye!")
                sys.exit()
            # If no, loop restarts back at the login screen

if __name__ == "__main__":
    main()