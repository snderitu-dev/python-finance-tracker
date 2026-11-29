import sqlite3
import os
import time
from colorama import init, Fore, Style

init(autoreset=True)

# The database file will be created in your folder
DB_FILE = "my_finances.db"

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def setup_database():
    """Creates the database and tables if they don't exist."""
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()

    # Create a table for transactions
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS transactions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            type TEXT NOT NULL,
            category TEXT NOT NULL,
            amount REAL NOT NULL,
            description TEXT,
            date TEXT NOT NULL
        )
    ''')
    conn.commit()
    conn.close()

def add_transaction(t_type):
    clear_screen()
    print(Fore.CYAN + "="*50)
    print(Fore.MAGENTA + f"         📝 ADD NEW {t_type.upper()}")
    print(Fore.CYAN + "="*50)

    category = input("Enter category (e.g., Food, Salary, Rent, Transport): ").strip().capitalize()

    try:
        amount = float(input(f"Enter amount (Ksh): "))
    except ValueError:
        print(Fore.RED + "❌ Invalid amount. Please enter numbers only.")
        time.sleep(1.5)
        return

    description = input("Enter a brief description (optional): ").strip()
    date = time.strftime("%Y-%m-%d")

    # Save to database
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO transactions (type, category, amount, description, date)
        VALUES (?, ?, ?, ?, ?)
    ''', (t_type, category, amount, description,date))
    conn.commit()
    conn.close()

    print(Fore.GREEN + f"\n✅ {t_type} of Ksh {amount:,.2f} saved successfully!")
    time.sleep(1.5)

def view_dashboard():
    clear_screen()
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()

    # 1. Calculate Totals using SQL Math
    cursor.execute("SELECT SUM(amount) FROM transactions WHERE type = 'Income'")
    total_income = cursor.fetchone()[0] or 0.0

    cursor.execute("SELECT SUM(amount) FROM transactions WHERE type = 'Expense'")
    total_expense = cursor.fetchone()[0] or 0.0

    balance = total_income - total_expense
    balance_color = Fore.GREEN if balance >= 0 else Fore.RED

    print(Fore.CYAN + "="*60)
    print(Fore.WHITE + "                💰 PERSONAL FINANCE DASHBOARD 💰")
    print(Fore.CYAN + "="*60)
    print(f" Total Income:      {Fore.GREEN}Ksh {total_income:,.2f}")
    print(f" Total Expenses:    {Fore.RED}Ksh {total_expense:,.2f}")
    print(f" Current Balance:   {balance_color}Ksh {balance:,.2f}")
    print(Fore.CYAN + "="*60)

    # 2. Show Recent Transactions
    print(Fore.WHITE + "\n--- RECENT TRANSACTION (Last 10) ---")
    cursor.execute("SELECT type, category, amount, date, description FROM transactions ORDER BY id DESC LIMIT 10")
    transactions = cursor.fetchall()

    if not transactions:
        print(Fore.YELLOW + " No transactions found. Start adding some!")
    else:
        for t in transactions:
            t_type, category, amount, date, desc = t
            color = Fore.GREEN if t_type == 'Income' else Fore.RED
            sign = "+" if t_type == 'Income' else "-"

            # Format description so it doesn't break the table
            desc_text = f"({desc})" if desc else ""
            print(f" {date} | {color}{sign} Ksh {amount:,.2f}{Style.RESET_ALL} | {category:<10} | {desc_text}")

    conn.close()
    print(Fore.CYAN + "="*60)
    input(Fore.WHITE + "\nPress Enter to return to main menu...")

def main_menu():
    setup_database()
    while True:
        clear_screen()
        print(Fore.MAGENTA + "="*50)
        print(Fore.CYAN + "     💵 FINANCIAL TRACKER OS v1.0 💵")
        print(Fore.MAGENTA + "="*50)
        print("1. View Dashboard")
        print("2. Add Income")
        print("3. Add Expense")
        print("4. Exit")

        choice = input(Fore.WHITE + "\nSelect an option (1-4): ")

        if choice == '1':
            view_dashboard()
        elif choice == '2':
            add_transaction("Income")
        elif choice == '3':
            add_transaction("Expense")
        elif choice == '4':
            print(Fore.CYAN + "\nGoodbye! Keep grinding and saving. 💸")
            break
        else:
            print(Fore.RED + "Invalid choice.")
            time.sleep(1)

if __name__ == "__main__":
    try:
        main_menu()
    except KeyboardInterrupt:
        print("\nSystem closed.")