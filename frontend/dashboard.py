
import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from datetime import date

from backend.exporter import export_transactions

from backend.transactions import (
    add_transaction,
    get_transactions,
    get_filtered_transactions,
    delete_transaction
)


class Dashboard:

    def __init__(self, parent):

        self.parent = parent
        self.parent.configure(bg="#F4F6F9")

        self.create_dashboard()
        self.refresh_transactions()

    def create_dashboard(self):

        # Dashboard heading
        heading = tk.Label(
            self.parent,
            text="Financial Overview",
            font=("Arial", 20, "bold"),
            bg="#F4F6F9",
            fg="#1E293B"
        )

        heading.pack(anchor="w", pady=(0, 15))

        # Summary cards
        cards_frame = tk.Frame(
            self.parent,
            bg="#F4F6F9"
        )

        cards_frame.pack(fill="x", pady=10)

        self.income_label = self.create_card(
            cards_frame, "Total Income", "₹0.00", 0
        )

        self.expense_label = self.create_card(
            cards_frame, "Total Expenses", "₹0.00", 1
        )

        self.balance_label = self.create_card(
            cards_frame, "Available Balance", "₹0.00", 2
        )

        # Transaction form
        form_frame = tk.LabelFrame(
            self.parent,
            text="Add New Transaction",
            font=("Arial", 12, "bold"),
            bg="white",
            padx=15,
            pady=15
        )

        form_frame.pack(fill="x", pady=15)

        tk.Label(form_frame, text="Title", bg="white").grid(
            row=0, column=0, sticky="w"
        )

        self.title_entry = ttk.Entry(form_frame, width=22)
        self.title_entry.grid(row=1, column=0, padx=5, pady=5)

        tk.Label(form_frame, text="Amount", bg="white").grid(
            row=0, column=1, sticky="w"
        )

        self.amount_entry = ttk.Entry(form_frame, width=15)
        self.amount_entry.grid(row=1, column=1, padx=5, pady=5)

        tk.Label(form_frame, text="Category", bg="white").grid(
            row=0, column=2, sticky="w"
        )

        self.category_box = ttk.Combobox(
            form_frame,
            values=[
                "Food",
                "Transport",
                "Shopping",
                "Bills",
                "Entertainment",
                "Salary",
                "Other"
            ],
            state="readonly",
            width=17
        )

        self.category_box.grid(row=1, column=2, padx=5, pady=5)
        self.category_box.set("Food")

        tk.Label(form_frame, text="Type", bg="white").grid(
            row=0, column=3, sticky="w"
        )

        self.type_box = ttk.Combobox(
            form_frame,
            values=["Income", "Expense"],
            state="readonly",
            width=12
        )

        self.type_box.grid(row=1, column=3, padx=5, pady=5)
        self.type_box.set("Expense")

        tk.Label(form_frame, text="Date (YYYY-MM-DD)", bg="white").grid(
            row=0, column=4, sticky="w"
        )

        self.date_entry = ttk.Entry(form_frame, width=15)
        self.date_entry.grid(row=1, column=4, padx=5, pady=5)
        self.date_entry.insert(0, date.today().isoformat())

        add_button = ttk.Button(
            form_frame,
            text="Add Transaction",
            command=self.add_new_transaction
        )

        add_button.grid(row=1, column=5, padx=10)

        # Transaction history
        history_frame = tk.LabelFrame(
            self.parent,
            text="Transaction History",
            font=("Arial", 12, "bold"),
            bg="white",
            padx=10,
            pady=10
        )

        history_frame.pack(fill="both", expand=True, pady=10)

        
        # Search and filter controls
        filter_frame = tk.Frame(
            history_frame,
            bg="white"
        )

        filter_frame.pack(fill="x", pady=10)

        # Search field
        tk.Label(
            filter_frame,
            text="Search:",
            bg="white"
        ).pack(side="left", padx=5)

        self.search_entry = ttk.Entry(
            filter_frame,
            width=16
        )

        self.search_entry.pack(side="left", padx=5)

        # Category filter
        tk.Label(
            filter_frame,
            text="Category:",
            bg="white"
        ).pack(side="left", padx=5)

        self.category_filter = ttk.Combobox(
            filter_frame,
            values=[
                "All",
                "Food",
                "Transport",
                "Shopping",
                "Bills",
                "Entertainment",
                "Salary",
                "Other"
            ],
            state="readonly",
            width=14
        )

        self.category_filter.pack(side="left", padx=5)
        self.category_filter.set("All")

        # Transaction type filter
        tk.Label(
            filter_frame,
            text="Type:",
            bg="white"
        ).pack(side="left", padx=5)

        self.type_filter = ttk.Combobox(
            filter_frame,
            values=["All", "Income", "Expense"],
            state="readonly",
            width=10
        )

        self.type_filter.pack(side="left", padx=5)
        self.type_filter.set("All")

        # Start date
        tk.Label(
            filter_frame,
            text="From:",
            bg="white"
        ).pack(side="left", padx=5)

        self.start_date_filter = ttk.Entry(
            filter_frame,
            width=12
        )

        self.start_date_filter.pack(side="left", padx=5)

        # End date
        tk.Label(
            filter_frame,
            text="To:",
            bg="white"
        ).pack(side="left", padx=5)

        self.end_date_filter = ttk.Entry(
            filter_frame,
            width=12
        )

        self.end_date_filter.pack(side="left", padx=5)

        # Apply filters
        ttk.Button(
            filter_frame,
            text="Search / Filter",
            command=self.apply_filters
        ).pack(side="left", padx=5)

        # Reset filters
        ttk.Button(
            filter_frame,
            text="Reset",
            command=self.reset_filters
        ).pack(side="left", padx=5)


        columns = (
            "ID",
            "Title",
            "Amount",
            "Category",
            "Type",
            "Date"
        )

        self.transaction_table = ttk.Treeview(
            history_frame,
            columns=columns,
            show="headings",
            height=8
        )

        for column in columns:
            self.transaction_table.heading(
                column,
                text=column
            )

            self.transaction_table.column(
                column,
                width=120,
                anchor="center"
            )

        self.transaction_table.pack(
            fill="both",
            expand=True
        )

        button_frame = tk.Frame(
            history_frame,
            bg="white"
        )

        button_frame.pack(anchor="e", pady=10)

        export_button = ttk.Button(
            button_frame,
            text="Export CSV",
            command=self.export_csv
        )

        export_button.pack(side="left", padx=5)

        delete_button = ttk.Button(
            button_frame,
            text="Delete Selected Transaction",
            command=self.delete_selected_transaction
        )

        delete_button.pack(side="left", padx=5)

        

    def create_card(self, parent, title, value, column):

        card = tk.Frame(
            parent,
            bg="white",
            padx=20,
            pady=15,
            highlightbackground="#E2E8F0",
            highlightthickness=1
        )

        card.grid(
            row=0,
            column=column,
            padx=8,
            sticky="nsew"
        )

        parent.grid_columnconfigure(column, weight=1)

        tk.Label(
            card,
            text=title,
            font=("Arial", 11),
            bg="white",
            fg="#64748B"
        ).pack(anchor="w")

        value_label = tk.Label(
            card,
            text=value,
            font=("Arial", 20, "bold"),
            bg="white",
            fg="#1E293B"
        )

        value_label.pack(anchor="w", pady=8)

        return value_label

    def add_new_transaction(self):

        title = self.title_entry.get().strip()
        amount_text = self.amount_entry.get().strip()
        category = self.category_box.get()
        transaction_type = self.type_box.get()
        transaction_date = self.date_entry.get().strip()

        if not title or not amount_text or not transaction_date:
            messagebox.showerror(
                "Input Error",
                "Please fill in all required fields."
            )
            return

        try:
            amount = float(amount_text)

            if amount <= 0:
                raise ValueError

            date.fromisoformat(transaction_date)

        except ValueError:
            messagebox.showerror(
                "Input Error",
                "Enter a positive amount and a valid date (YYYY-MM-DD)."
            )
            return

        try:
            add_transaction(
                title,
                amount,
                category,
                transaction_type,
                transaction_date
            )

            self.title_entry.delete(0, tk.END)
            self.amount_entry.delete(0, tk.END)

            self.refresh_transactions()

        except Exception as error:
            messagebox.showerror(
                "Database Error",
                str(error)
            )

    # def refresh_transactions(self):

    #     for item in self.transaction_table.get_children():
    #         self.transaction_table.delete(item)

    #     transactions = get_transactions()

    #     total_income = 0
    #     total_expenses = 0

    #     for transaction in transactions:

    #         transaction_id, title, amount, category, transaction_type, transaction_date = transaction

    #         if transaction_type == "Income":
    #             total_income += amount
    #         else:
    #             total_expenses += amount

    #         self.transaction_table.insert(
    #             "",
    #             tk.END,
    #             values=(
    #                 transaction_id,
    #                 title,
    #                 f"₹{amount:.2f}",
    #                 category,
    #                 transaction_type,
    #                 transaction_date
    #             )
    #         )

    #     balance = total_income - total_expenses

    #     self.income_label.config(
    #         text=f"₹{total_income:,.2f}"
    #     )

    #     self.expense_label.config(
    #         text=f"₹{total_expenses:,.2f}"
    #     )

    #     self.balance_label.config(
    #         text=f"₹{balance:,.2f}"
    #     )



    # def refresh_transactions(self):

    #     # Calculate overall financial totals
    #     all_transactions = get_transactions()

    #     total_income = 0
    #     total_expenses = 0

    #     for transaction in all_transactions:

    #         amount = transaction[2]
    #         transaction_type = transaction[4]

    #         if transaction_type == "Income":
    #             total_income += amount
    #         else:
    #             total_expenses += amount

    #     balance = total_income - total_expenses

    #     self.income_label.config(
    #         text=f"₹{total_income:,.2f}"
    #     )

    #     self.expense_label.config(
    #         text=f"₹{total_expenses:,.2f}"
    #     )

    #     self.balance_label.config(
    #         text=f"₹{balance:,.2f}"
    #     )

    #     # Retrieve filtered transaction records
    #     transactions = get_filtered_transactions(
    #         self.search_entry.get().strip(),
    #         self.category_filter.get(),
    #         self.type_filter.get(),
    #         self.start_date_filter.get().strip(),
    #         self.end_date_filter.get().strip()
    #     )

    #     self.display_transactions(transactions)


    def refresh_transactions(self):

        # Calculate overall financial totals
        all_transactions = get_transactions()

        total_income = 0
        total_expenses = 0

        for transaction in all_transactions:

            amount = transaction[2]
            transaction_type = transaction[4]

            if transaction_type == "Income":
                total_income += amount
            else:
                total_expenses += amount

        balance = total_income - total_expenses

        self.income_label.config(
            text=f"₹{total_income:,.2f}"
        )

        self.expense_label.config(
            text=f"₹{total_expenses:,.2f}"
        )

        self.balance_label.config(
            text=f"₹{balance:,.2f}"
        )

        # Retrieve filtered transaction records
        transactions = get_filtered_transactions(
            self.search_entry.get().strip(),
            self.category_filter.get(),
            self.type_filter.get(),
            self.start_date_filter.get().strip(),
            self.end_date_filter.get().strip()
        )

        self.display_transactions(transactions)


    def display_transactions(self, transactions):

        # Clear existing table records
        for item in self.transaction_table.get_children():
            self.transaction_table.delete(item)

        # Display filtered records
        for transaction in transactions:

            transaction_id, title, amount, category, transaction_type, transaction_date = transaction

            self.transaction_table.insert(
                "",
                tk.END,
                values=(
                    transaction_id,
                    title,
                    f"₹{amount:,.2f}",
                    category,
                    transaction_type,
                    transaction_date
                )
            )



    def display_transactions(self, transactions):

        # Clear existing table records
        for item in self.transaction_table.get_children():
            self.transaction_table.delete(item)

        # Display filtered records
        for transaction in transactions:

            transaction_id, title, amount, category, transaction_type, transaction_date = transaction

            self.transaction_table.insert(
                "",
                tk.END,
                values=(
                    transaction_id,
                    title,
                    f"₹{amount:,.2f}",
                    category,
                    transaction_type,
                    transaction_date
                )
            )






    def apply_filters(self):

        search_text = self.search_entry.get().strip()
        category = self.category_filter.get()
        transaction_type = self.type_filter.get()

        start_date = self.start_date_filter.get().strip()
        end_date = self.end_date_filter.get().strip()

        try:

            if start_date:
                date.fromisoformat(start_date)

            if end_date:
                date.fromisoformat(end_date)

            if start_date and end_date:
                if start_date > end_date:
                    raise ValueError("Start date must before end date.")

        except ValueError:
            messagebox.showerror(
                "Invalid Date",
                "Enter valid dates in YYYY-MM-DD format"
            )
            return
        transactions = get_filtered_transactions(
            search_text,
            category,
            transaction_type,
            start_date,
            end_date

        )

        self.display_transactions(transactions)


    def reset_filters(self):

        self.search_entry.delete(0, tk.END)

        self.category_filter.set("All")

        self.type_filter.set("All")

        self.start_date_filter.delete(0, tk.END)

        self.end_date_filter.delete(0, tk.END)

        self.refresh_transactions()
                


    

    def delete_selected_transaction(self):

        selected = self.transaction_table.selection()

        if not selected:
            messagebox.showwarning(
                "Selection Required",
                "Please select a transaction first."
            )
            return

        confirm = messagebox.askyesno(
            "Confirm Delete",
            "Are you sure you want to delete this transaction?"
        )

        if confirm:

            transaction = self.transaction_table.item(
                selected[0],
                "values"
            )

            transaction_id = int(transaction[0])

            delete_transaction(transaction_id)

            self.refresh_transactions()



    
    def export_csv(self):

        file_path = filedialog.asksaveasfilename(
            defaultextension=".csv",
            filetypes=[
                ("CSV Files", "*.csv")
            ],
            initialfile="expense_transactions.csv"
        )

        if not file_path:
            return

        try:
            count = export_transactions(file_path)

            messagebox.showinfo(
                "Export Successful",
                f"Successfully exported {count} transactions!"
            )

        except Exception as error:
            messagebox.showerror(
                "Export Error",
                str(error)
            )
          