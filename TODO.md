# TODO: Finance Tracker UI Implementation

## Steps from Approved Plan (Updated with Feedback)

1. **[x] Update helpers.py**
   - Import datetime.
   - Modify add_transaction: Add optional date param (default datetime.today().strftime('%Y-%m-%d')), include in transaction dict.
   - Add new function calculate_category_expenses(): Return dict {category: sum of expense amounts for that category}.
   - Ensure load/save handles 'date' key (backward compat: if missing, set to 'N/A').

2. **[x] Update gui.py**
   - Import necessary: ttk, datetime, csv (for export).
   - Define categories = ['Food', 'Transport', 'Utilities', 'Savings', 'Other'].
   - Restructure layout:
     - Use ttk.PanedWindow(orient='horizontal') for left/right split.
     - Left Frame: ttk.Label/Entry for Date (default today), Description, Amount; ttk.Combobox for Type ('Income', 'Expense'), Category (from list); ttk.Button for Clear (reset fields), Add (add txn, update display).
     - Right Frame: ttk.Labels for Total Income, Total Expenses, Current Balance (update dynamically); Sub-section for Category Expenses (e.g., loop to create Labels like "Food: $100").
     - Bottom Frame: ttk.Treeview with columns ('Date', 'Description', 'Category', 'Type', 'Amount'), headings clickable for sorting; Search Entry + Button to filter rows by desc/cat; Export Button (save Treeview data to CSV).
   - Apply dark theme: root.tk_setPalette(background='#2c2c2c', foreground='white', activeBackground='#404040', etc.); style widgets accordingly.
   - Update functions:
     - add_transaction_gui: Get date from entry (or default), validate, call helpers.add_transaction, clear fields, update_display.
     - clear_fields: Reset all inputs to defaults.
     - update_display: Get totals from calculate_summary; get cat_exp from calculate_category_expenses; update right labels; clear Treeview and insert rows with values=(t['date'], t['desc'], ...); handle missing 'date' as 'N/A'.
     - New filter_search: On search, clear Treeview, insert filtered transactions.
     - New export_to_csv: Write current transactions to 'export.csv'.
   - Remove old grid/scrolledtext/save/load buttons (add Save if needed via helpers.save_transactions).
   - Set root.geometry("900x600"); load_transactions() on init; update_display().

3. **[x] Update main.py**
   - Comment out CLI loop.
   - Add: from gui import root; if __name__ == "__main__": load_transactions(); root.mainloop().

4. **[x] Testing and Verification**
   - Run `python finance_tracker/main.py` to launch GUI.
   - Verify: Layout matches screenshot (left form, right summary w/ cat spends, bottom table); dark theme; add txn (with date, predefined cat); summary updates; search filters table; sorting by clicking headers; export creates CSV.
   - Load existing data.json (add 'date'='N/A' if missing via edit or manual).
   - Edge cases: Empty data, negative amounts (validate), custom cat (allow via Combobox editable=True).
   - Darken category expense text color in gui.py to '#333333' for better readability.

5. **[x] Update Documentation**
   - Edit README.md: Describe new GUI features, how to run, predefined categories, search/export usage.

Progress: Steps will be marked [x] as completed.

## New Task: Fix Empty Table in GUI (Add Sample Data)

6. **[ ] Update data.json**
   - Add 3 sample transactions: 1 income (e.g., Salary, category 'Other', $5000, date 2023-10-01), 2 expenses (e.g., Groceries in 'Food' $150, Bus in 'Transport' $20, dates 2023-10-02/03).
   - Format as list of dicts matching schema: {'description': str, 'category': str, 'amount': float, 'type': 'income'/'expense', 'date': str}.

7. **[ ] Update README.md**
   - Add note: "The app includes sample transactions in data.json for demo. Delete or edit them to add your own."

8. **[ ] Testing**
   - Run `python finance_tracker/main.py` (or gui.py directly).
   - Verify: Table shows 3 rows; summary updates (Income: $5000, Expenses: $170, Balance: $4830); category expenses list shows Food/Transport; search/filter works on samples.
   - Add a new transaction via GUI, confirm it saves to data.json and updates display.

9. **[ ] Completion**

## New Steps: Fix Empty Table in GUI (Add Sample Data)

6. **[ ] Add sample transactions to data.json**
   - Create 3 sample entries: e.g., Income (Salary, $2000, today), Expense (Food, $50, today), Expense (Transport, $20, yesterday).
   - Format: List of dicts with keys 'description', 'category', 'amount', 'type', 'date'.
   - Ensure valid categories from gui.py (e.g., 'Food', 'Transport').

7. **[ ] Update README.md**
   - Add note: "The app includes sample transactions in data.json for demo. Delete or edit them to add your own."

8. **[ ] Test and Verify**
   - Run `python finance_tracker/main.py` to launch GUI.
   - Confirm: Table shows 3 rows; summary updates (e.g., Income $2000, Expenses $70, Balance $1930); category expenses list (Food: $50, Transport: $20).
   - Test adding a new transaction and exporting CSV.

## Fix Empty Table Issue - Path Mismatch and GUI Refresh (Approved Plan)

### Information Gathered (Summary)
- File path mismatch: load/save use relative 'data.json' (saves to parent cwd), but VSCode shows empty ./finance_tracker/data.json.
- GUI table not updating visually despite successful add/save (possible Tkinter refresh lag).
- Root ./data.json has 4 existing transactions to migrate.
- helpers.py: Global transactions list managed correctly, but paths need fixing.
- gui.py: update_display repopulates tree, but needs forced refresh and consistent styling/tags.

### Plan Steps
1. **[x] Migrate Data**: Copy content from ./data.json to ./finance_tracker/data.json to preserve existing 4 transactions.

2. **[x] Update helpers.py**:
   - Add `import os` at top.
   - In `load_transactions()` and `save_transactions()`, change default filename to `os.path.join(os.path.dirname(__file__), 'data.json')` for project-relative path.
   - In `load_transactions()`, after loading, add `print(f"Loaded {len(transactions)} transactions from data.json")` for debug.

3. **[x] Update gui.py**:
   - Add `import os` at top.
   - In `export_to_csv()`, change `open('export.csv', ...)` to `open(os.path.join(os.path.dirname(__file__), 'export.csv'), ...)`.
   - In `update_display()`, after the for loop inserting to tree, add `tree.update_idletasks()` to force GUI refresh.
   - After tree creation, add `tree.tag_configure('even', background='#2d2d2d', foreground='#ffffff')` and `tree.tag_configure('odd', background='#1e1e1e', foreground='#ffffff')`.
   - Remove `style.configure('even.Treeview', ...)` and `style.configure('odd.Treeview', ...)` as they are unused.
   - In `filter_search()`, add tags to tree.insert: `tag = 'even' if sum(1 for t in transactions if (not query or query in t['description'].lower() or query in t['category'].lower()) up to current index % 2 == 0 else 'odd'`, but simplify to sequential tags; insert with `tags=(tag,)`.

4. **[x] Stop Running App**: User to Ctrl+C in terminal to stop current `python finance_tracker/main.py`.

5. **[x] Test and Verify**:
   - Rerun `python finance_tracker/main.py`.
   - Confirm: Console shows "Loaded 4 transactions...", table populates with existing data on start.
   - Add a new transaction: Should appear in table immediately, summary updates, console "Transaction added successfully!", "Transactions saved successfully!".
   - Check ./finance_tracker/data.json has updated content.
   - Test search/filter, export (creates ./finance_tracker/export.csv).

6. **[ ] Update README.md**: Add note: "Data is stored in finance_tracker/data.json. Ensure the app is run from the parent directory or paths are relative to script location."

Progress: Steps marked [x] as completed.

## Fix Double Mainloop Issue - Empty Table on Startup (Approved Plan)

### Information Gathered (Summary)
- Double root.mainloop() call: gui.py runs it on import, main.py calls it again, disrupting initial load_display sequence.
- Data loads into memory (json has entries), but Treeview doesn't populate due to event loop conflict.
- helpers.py globals (transactions) shared correctly via import *.

### Plan Steps
1. **[x] Update gui.py**
   - Remove `root.mainloop()` at the end to prevent auto-start on import.
   - Add `def setup_gui():` function containing `load_transactions()`, `clear_fields()`, `update_display()`.
   - Keep all other GUI setup (widgets, styles, functions) unchanged.

2. **[x] Update main.py**
   - Add `from gui import root, setup_gui`.
   - In `main()`: Call `setup_gui()` after imports, then `root.mainloop()`.
   - Remove redundant `load_transactions()` call.

3. **[x] Testing and Verification**
   - Run `python finance_tracker/main.py` from parent directory.
   - Confirm: On startup, table populates with all transactions from data.json (6 rows expected).
   - Add a new transaction via GUI: Verify it appears immediately in table, summaries update, saves to data.json.
   - Check no console errors; search/filter works on loaded data.
   - Edge case: Restart app → data persists and displays.

4. **[x] Update Documentation (Optional)**
   - Add to README.md: Note on running via main.py for proper initialization.

Progress: Steps marked [x] as completed after each edit/test.

## Fix Unrealistic Summary Numbers - Update Sample Data (Post-Fix Cleanup)

### Information Gathered (Summary)
- After mainloop fix, table displays data, but summaries show huge/unrealistic totals (e.g., Expenses ~$100B) due to test data in data.json (e.g., 49M, 1T amounts).
- No code error—data.json needs realistic samples for demo/usability.

### Plan Steps
1. **[x] Update data.json**
   - Replace with 4 realistic transactions: 2 incomes (Salary $2000 Other, Freelance $500 Other), 2 expenses (Groceries $50 Food, Gas $30 Transport).
   - Dates: 2024-10-01/02 for relevance.
   - Expected: Income $2500, Expenses $80, Balance $2420; Categories: Food $50, Transport $30.

2. **[ ] Testing**
   - Stop active terminals (Ctrl+C).
   - Run `python finance_tracker/main.py`.
   - Confirm: "Loaded 4 transactions"; table shows 4 rows; summaries reasonable (no huge numbers); add new txn updates correctly.

3. **[ ] Update README.md**
   - Add: "Sample data in data.json includes realistic transactions for demo. Edit or delete to start fresh."

Progress: Steps marked [x] as completed.
