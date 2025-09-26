# gui.py - GUI logic using Tkinter for Personal Finance Tracker

import tkinter as tk
from tkinter import messagebox, ttk
import datetime
import csv
import os
from helpers import *

transactions = []

categories = ['Food', 'Transport', 'Utilities', 'Savings', 'Other']

def clear_fields():
    today = datetime.datetime.today().strftime('%Y-%m-%d')
    date_entry.delete(0, tk.END)
    date_entry.insert(0, today)
    desc_entry.delete(0, tk.END)
    amt_entry.delete(0, tk.END)
    type_combo.set('Income')
    cat_combo.set(categories[0])
    search_entry.delete(0, tk.END)
    filter_search()  # Reset to full view

def add_transaction_gui():
    global transactions
    date = date_entry.get().strip()
    desc = desc_entry.get().strip()
    cat = cat_combo.get().strip()
    amt = amt_entry.get().strip()
    typ = type_combo.get().lower()

    if not desc or not cat or not amt or not typ or typ not in ['income', 'expense']:
        messagebox.showerror("Error", "All fields are required and valid!")
        return

    try:
        transactions = add_transaction(transactions, desc, cat, amt, typ, date if date else None)
        messagebox.showinfo("Success", "Transaction added successfully!")
        clear_fields()
        update_display()
        save_transactions(transactions)
    except ValueError as e:
        messagebox.showerror("Error", str(e))
    except Exception as e:
        messagebox.showerror("Error", f"Unexpected error: {e}")

def update_display():
    print(f"Number of transactions in update_display: {len(transactions)}")
    total_income, total_expense, balance = calculate_summary(transactions)
    income_label.config(text=f"Total Income: ${total_income:.2f}")
    expense_label.config(text=f"Total Expenses: ${total_expense:.2f}")
    balance_label.config(text=f"Current Balance: ${balance:.2f}")

    cat_exp = calculate_category_expenses(transactions)
    for child in cat_frame.winfo_children():
        child.destroy()
    if cat_exp:
        for cat, amt in sorted(cat_exp.items()):
            cat_label = tk.Label(cat_frame, text=f"{cat}: ${amt:.2f}", bg=root_bg, fg='#333333', font=('Arial', 10))
            cat_label.pack(anchor='w')
    else:
        ttk.Label(cat_frame, text="No expenses yet", style='Dark.TLabel').pack(anchor='w')

    tree.delete(*tree.get_children())
    for i, t in enumerate(transactions):
        tag = 'even' if i % 2 == 0 else 'odd'
        tree.insert('', 'end', values=(
            t['date'],
            t['description'],
            t['category'],
            t['type'].capitalize(),
            f"${t['amount']:.2f}"
        ), tags=(tag,))
    tree.update_idletasks()
    root.update_idletasks()

def filter_search():
    query = search_entry.get().lower()
    tree.delete(*tree.get_children())
    i = 0
    for t in transactions:
        if not query or query in t['description'].lower() or query in t['category'].lower():
            tag = 'even' if i % 2 == 0 else 'odd'
            tree.insert('', 'end', values=(
                t['date'],
                t['description'],
                t['category'],
                t['type'].capitalize(),
                f"${t['amount']:.2f}"
            ), tags=(tag,))
            i += 1
    tree.update_idletasks()

def export_to_csv():
    try:
        export_path = os.path.join(os.path.dirname(__file__), 'export.csv')
        with open(export_path, 'w', newline='') as f:
            writer = csv.writer(f)
            writer.writerow(['Date', 'Description', 'Category', 'Type', 'Amount'])
            for t in transactions:
                writer.writerow([t['date'], t['description'], t['category'], t['type'], t['amount']])
        messagebox.showinfo("Export Success", f"Transactions exported to {export_path}")
    except Exception as e:
        messagebox.showerror("Export Error", str(e))

def sort_tree(col):
    # Simple ascending sort for now
    data = [(tree.set(child, col), child) for child in tree.get_children('')]
    data.sort()
    for index, (val, child) in enumerate(data):
        tree.move(child, '', index)
    tree.heading(col, command=lambda c=col: sort_tree(c))

# Create main window
root_bg = "#C2C2C2"
root = tk.Tk()
root.title("Personal Finance Tracker")
root.geometry("900x600")
root.configure(bg=root_bg)

# Style for colorful dark theme
style = ttk.Style()
style.theme_use('clam')
style.configure('Dark.TLabel', background=root_bg, foreground="#000000", font=('Arial', 10))
style.configure('Dark.TButton', background='#404040', foreground='#ffffff', font=('Arial', 10))
style.configure('Green.TButton', background='#28a745', foreground='#ffffff', font=('Arial', 10))
style.map('Green.TButton', background=[('active', '#20c997'), ('pressed', '#1e7e34')])
style.configure('Orange.TButton', background='#fd7e14', foreground='#ffffff', font=('Arial', 10))
style.map('Orange.TButton', background=[('active', '#e86a0b'), ('pressed', '#d65a00')])
style.configure('Blue.TButton', background='#007bff', foreground='#ffffff', font=('Arial', 10))
style.map('Blue.TButton', background=[('active', '#0069d9'), ('pressed', '#0056b3')])
style.configure('Dark.TFrame', background=root_bg)
style.configure('Dark.Treeview', background='white', foreground='black', fieldbackground='white', font=('Arial', 9))
style.configure('Dark.Treeview.Heading', background='lightgray', foreground='black', font=('Arial', 10, 'bold'))
style.map('Dark.Treeview', background=[('selected', "#007bff")], foreground=[('selected', 'white')])
style.map('Dark.Treeview.Heading', background=[('active', '#d3d3d3')])

# Configure grid layout for root
root.grid_rowconfigure(0, weight=1)
root.grid_rowconfigure(1, weight=1)
root.grid_columnconfigure(0, weight=1)

# Paned window for left/right split
paned = ttk.PanedWindow(root, orient='horizontal')
paned.grid(row=0, column=0, sticky='nsew')

# Left frame - Input panel
left_frame = ttk.Frame(paned, padding="10", style='Dark.TFrame')
paned.add(left_frame, weight=1)

ttk.Label(left_frame, text="Date:", style='Dark.TLabel').grid(row=0, column=0, sticky='w', pady=2)
date_entry = ttk.Entry(left_frame, width=20)
date_entry.grid(row=0, column=1, sticky='w', pady=2)

ttk.Label(left_frame, text="Description:", style='Dark.TLabel').grid(row=1, column=0, sticky='w', pady=2)
desc_entry = ttk.Entry(left_frame, width=20)
desc_entry.grid(row=1, column=1, sticky='w', pady=2)

ttk.Label(left_frame, text="Amount:", style='Dark.TLabel').grid(row=2, column=0, sticky='w', pady=2)
amt_entry = ttk.Entry(left_frame, width=20)
amt_entry.grid(row=2, column=1, sticky='w', pady=2)

ttk.Label(left_frame, text="Type:", style='Dark.TLabel').grid(row=3, column=0, sticky='w', pady=2)
type_combo = ttk.Combobox(left_frame, values=['Income', 'Expense'], state='readonly', width=17)
type_combo.grid(row=3, column=1, sticky='w', pady=2)
type_combo.set('Income')

ttk.Label(left_frame, text="Category:", style='Dark.TLabel').grid(row=4, column=0, sticky='w', pady=2)
cat_combo = ttk.Combobox(left_frame, values=categories, state='readonly', width=17)
cat_combo.grid(row=4, column=1, sticky='w', pady=2)
cat_combo.set(categories[0])

ttk.Button(left_frame, text="Clear", command=clear_fields, style='Orange.TButton').grid(row=5, column=0, pady=10)
ttk.Button(left_frame, text="Add Transaction", command=add_transaction_gui, style='Green.TButton').grid(row=5, column=1, pady=10)

# Right frame - Summary panel
right_frame = ttk.Frame(paned, padding="10", style='Dark.TFrame')
paned.add(right_frame, weight=1)

income_label = tk.Label(right_frame, text="Total Income: $0.00", bg=root_bg, fg='#28a745', font=('Arial', 12, 'bold'))
income_label.pack(anchor='w')

expense_label = tk.Label(right_frame, text="Total Expenses: $0.00", bg=root_bg, fg='#dc3545', font=('Arial', 12, 'bold'))
expense_label.pack(anchor='w')

balance_label = tk.Label(right_frame, text="Current Balance: $0.00", bg=root_bg, fg='#007bff', font=('Arial', 12, 'bold'))
balance_label.pack(anchor='w')

ttk.Label(right_frame, text="Category Spending:", style='Dark.TLabel', font=('Arial', 11, 'bold')).pack(anchor='w', pady=(10,0))

cat_frame = ttk.Frame(right_frame, style='Dark.TFrame')
cat_frame.pack(fill='x')

# Bottom frame - Transactions table
bottom_frame = ttk.Frame(root, padding="10", style='Dark.TFrame')
bottom_frame.grid(row=1, column=0, sticky='nsew')

# Search frame
search_frame = ttk.Frame(bottom_frame)
search_frame.pack(fill='x', pady=(0,5))
ttk.Label(search_frame, text="Search:", style='Dark.TLabel').pack(side='left')
search_entry = ttk.Entry(search_frame, width=20)
search_entry.pack(side='left', padx=5)
ttk.Button(search_frame, text="Filter", command=filter_search, style='Blue.TButton').pack(side='left')

# Export button
ttk.Button(bottom_frame, text="Export to CSV", command=export_to_csv, style='Blue.TButton').pack(anchor='e')

# Treeview frame
tree_frame = ttk.Frame(bottom_frame)
tree_frame.pack(fill='both', expand=True)

tree = ttk.Treeview(tree_frame, columns=('Date', 'Description', 'Category', 'Type', 'Amount'), show='headings', height=10, style='Dark.Treeview')

tree.heading('Date', text='Date', command=lambda: sort_tree('Date'))
tree.heading('Description', text='Description', command=lambda: sort_tree('Description'))
tree.heading('Category', text='Category', command=lambda: sort_tree('Category'))
tree.heading('Type', text='Type', command=lambda: sort_tree('Type'))
tree.heading('Amount', text='Amount', command=lambda: sort_tree('Amount'))

tree.column('Date', width=80, anchor='center')
tree.column('Description', width=150, anchor='w')
tree.column('Category', width=100, anchor='center')
tree.column('Type', width=80, anchor='center')
tree.column('Amount', width=100, anchor='e')

# Configure alternate row colors with tags
tree.tag_configure('even', background='white', foreground='black')
tree.tag_configure('odd', background='#f0f0f0', foreground='black')

v_scrollbar = ttk.Scrollbar(tree_frame, orient='vertical', command=tree.yview)
tree.configure(yscrollcommand=v_scrollbar.set)

h_scrollbar = ttk.Scrollbar(tree_frame, orient='horizontal', command=tree.xview)
tree.configure(xscrollcommand=h_scrollbar.set)

tree.grid(row=0, column=0, sticky='nsew')
v_scrollbar.grid(row=0, column=1, sticky='ns')
h_scrollbar.grid(row=1, column=0, sticky='ew')

tree_frame.grid_rowconfigure(0, weight=1)
tree_frame.grid_columnconfigure(0, weight=1)

def setup_gui():
    """Initialize the GUI by loading data and updating display."""
    global transactions
    transactions = load_transactions()
    clear_fields()
    update_display()

# Note: root.mainloop() will be called from main.py
