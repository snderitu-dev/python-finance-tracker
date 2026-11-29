# 💵 Python Finance Tracker

A terminal-based personal finance application built with Python and SQLite. It allows users to track their income and expenses, calculate their current balance, and view a history of recent transactions.

## 🛠️ Technologies Used
* **Python 3**
* **SQLite3** (for persistent database storage)
* **Colorama** (for terminal UI)

## ⚙️ Features
* Add income and expenses with categories, amounts, and descriptions.
* Automatically calculates total income, total expenses, and current balance using SQL aggregate functions.
* Data is saved to a local `my_finances.db` database file, meaning your data persists even after closing the program.
* Displays the last 10 transactions with color-coded income/expense formatting.

## 🚀 How to Run
1. Clone this repository.
2. Install the required library:
   ```bash
   pip install colorama
