# Personal Finance Tracker

A simple GUI application built with Python and Tkinter to track personal income and expenses. Features include adding transactions, viewing summaries, searching/filtering, and exporting data to CSV.

## Features

- Add income and expense transactions with categories
- View total income, expenses, and balance
- Category-wise expense breakdown
- Search and filter transactions
- Export transactions to CSV
- Persistent data storage in JSON format

## Quick Start

1. **Clone or Download** the project files.
2. **Ensure Python is installed** (version 3.6+ recommended).
3. **Run the Application**:
   ```bash
   python finance_tracker/main.py
   ```
   The application will automatically load any saved transactions from `data.json` and display them in the interface.

## Current Status

✅ The **Personal Finance Tracker** application is now running successfully. On startup, it loads existing transactions from `data.json` (11 in this case) without errors, and launches the Tkinter GUI for managing income and expenses. The interface is fully functional for adding, viewing, and exporting transactions.

## Usage Flow

1. **Launch the App**: Run `python finance_tracker/main.py` to start the application. It will load existing transactions from `data.json`.
2. **Add a Transaction**: Fill in the fields (Date, Description, Amount, Type, Category) and click "Add Transaction" to record income or expenses.
3. **View Summary**: Check the totals for income, expenses, and balance displayed at the top.
4. **Search/Filter**: Use the search bar to filter transactions by description or category for quick lookup.
5. **Export Data**: Click "Export to CSV" to save all transactions to `export.csv` for external analysis.
6. **Clear Fields**: Click "Clear" to reset the input fields for the next entry.

## Detailed Usage

- **Add Transaction**: Fill in the fields (Date, Description, Amount, Type, Category) and click "Add Transaction".
- **Search**: Use the search bar to filter transactions by description or category.
- **Export**: Click "Export to CSV" to save transactions to `export.csv`.
- **Clear**: Reset the input fields.

## File Structure

- `main.py`: Entry point of the application
- `gui.py`: GUI logic using Tkinter
- `helpers.py`: Utility functions for data handling
- `data.json`: Stores transaction data persistently

## Requirements

- Python 3.x
- Tkinter (usually included with Python)
