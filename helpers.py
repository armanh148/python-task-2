# helpers.py - Contains utility functions for the Personal Finance Tracker

import json
import datetime
import os

# Functions for managing transactions (list passed as parameter)

# Function to add a transaction
def add_transaction(transactions, description, category, amount, transaction_type, date=None):
    """
    Adds a new transaction to the transactions list.
    Validates inputs and handles exceptions.
    Returns the updated transactions list.
    """
    try:
        # Validate amount
        amount = float(amount)
        if amount < 0:
            raise ValueError("Amount cannot be negative.")

        # Validate transaction type
        if transaction_type.lower() not in ['income', 'expense']:
            raise ValueError("Transaction type must be 'income' or 'expense'.")

        # Validate category (basic check)
        if not category.strip():
            raise ValueError("Category cannot be empty.")

        # Capitalize description
        description = description.strip().capitalize()

        # Set date
        if date is None:
            date = datetime.datetime.today().strftime('%Y-%m-%d')

        # Create transaction dict
        transaction = {
            'description': description,
            'category': category.strip().capitalize(),
            'amount': amount,
            'type': transaction_type.lower(),
            'date': date
        }

        # Add to list
        transactions.append(transaction)
        print("Transaction added successfully!")
        return transactions

    except ValueError as e:
        print(f"Error: {e}")
        return transactions
    except Exception as e:
        print(f"Unexpected error: {e}")
        return transactions

# Function to display all transactions
def display_transactions(transactions):
    """
    Displays all transactions in a formatted way.
    """
    if not transactions:
        print("No transactions to display.")
        return

    print("\n--- All Transactions ---")
    for i, t in enumerate(transactions, 1):
        print(f"{i}. {t['description']} | {t['category']} | {t['amount']:.2f} | {t['type']}")
    print("------------------------\n")

# Function to calculate summary
def calculate_summary(transactions):
    """
    Calculates total income, total expense, and balance.
    """
    total_income = 0.0
    total_expense = 0.0

    for t in transactions:
        if t['type'] == 'income':
            total_income += t['amount']
        elif t['type'] == 'expense':
            total_expense += t['amount']

    balance = total_income - total_expense
    return total_income, total_expense, balance

# Recursive function to calculate total expenses
def recursive_sum_expenses(transactions, index=0):
    """
    Recursively sums all expense amounts.
    """
    if index >= len(transactions):
        return 0.0

    t = transactions[index]
    if t['type'] == 'expense':
        return t['amount'] + recursive_sum_expenses(transactions, index + 1)
    else:
        return recursive_sum_expenses(transactions, index + 1)

def calculate_category_expenses(transactions):
    """
    Calculates total expenses by category.
    Returns a dict {category: total_amount}.
    """
    cat_exp = {}
    for t in transactions:
        if t['type'] == 'expense':
            cat = t['category']
            if cat not in cat_exp:
                cat_exp[cat] = 0.0
            cat_exp[cat] += t['amount']
    return cat_exp

# Function to save transactions to JSON
def save_transactions(transactions, filename=None):
    """
    Saves transactions to a JSON file.
    """
    if filename is None:
        filename = os.path.join(os.path.dirname(__file__), 'data.json')
    try:
        with open(filename, 'w') as f:
            json.dump(transactions, f, indent=4)
        print("Transactions saved successfully!")
    except Exception as e:
        print(f"Error saving transactions: {e}")

# Function to load transactions from JSON
def load_transactions(filename=None):
    """
    Loads transactions from a JSON file.
    Returns the list of transactions.
    """
    if filename is None:
        filename = os.path.join(os.path.dirname(__file__), 'data.json')
    try:
        with open(filename, 'r') as f:
            transactions = json.load(f)
        # Backward compatibility: Add date if missing
        for txn in transactions:
            if 'date' not in txn:
                txn['date'] = 'N/A'
        print(f"Loaded {len(transactions)} transactions from data.json")
        print("Transactions loaded successfully!")
        return transactions
    except FileNotFoundError:
        print("No saved data found. Starting fresh.")
        return []
    except Exception as e:
        print(f"Error loading transactions: {e}")
        return []
