
import tkinter as tk
from tkinter import ttk, messagebox
from datetime import date

from backend.budgets import (
    set_budget,
    get_budget_status,
    delete_budget
)


class BudgetManager(ttk.Frame):

    def __init__(self, parent):
        super().__init__(parent, padding=20)

        self.selected_budget_id = None

        self.create_widgets()
        self.refresh_budgets()

    def create_widgets(self):

        title = ttk.Label(
            self,
            text="Monthly Budget Management",
            font=("Arial", 20, "bold")
        )
        title.pack(anchor="w", pady=(0, 15))

        # Budget input section
        input_frame = ttk.LabelFrame(
            self,
            text="Create or Update Budget",
            padding=15
        )
        input_frame.pack(fill="x", pady=10)

        ttk.Label(input_frame, text="Category").grid(
            row=0, column=0, sticky="w", padx=5, pady=5
        )

        self.category_var = tk.StringVar()

        self.category_box = ttk.Combobox(
            input_frame,
            textvariable=self.category_var,
            values=[
                "Food",
                "Bills",
                "Transport",
                "Shopping",
                "Entertainment",
                "Health",
                "Education",
                "Other"
            ],
            state="normal",
            width=20
        )
        self.category_box.grid(
            row=1, column=0, padx=5, pady=5
        )

        ttk.Label(input_frame, text="Monthly Limit (Rs.)").grid(
            row=0, column=1, sticky="w", padx=5, pady=5
        )

        self.limit_entry = ttk.Entry(
            input_frame,
            width=20
        )
        self.limit_entry.grid(
            row=1, column=1, padx=5, pady=5
        )

        ttk.Label(input_frame, text="Month (YYYY-MM)").grid(
            row=0, column=2, sticky="w", padx=5, pady=5
        )

        self.month_entry = ttk.Entry(
            input_frame,
            width=15
        )
        self.month_entry.insert(
            0, date.today().strftime("%Y-%m")
        )
        self.month_entry.grid(
            row=1, column=2, padx=5, pady=5
        )

        save_button = ttk.Button(
            input_frame,
            text="Save Budget",
            command=self.save_budget
        )
        save_button.grid(
            row=1, column=3, padx=10, pady=5
        )

        # Budget overview
        overview_frame = ttk.LabelFrame(
            self,
            text="Budget Overview",
            padding=15
        )
        overview_frame.pack(
            fill="both",
            expand=True,
            pady=10
        )

        columns = (
            "category",
            "budget",
            "spent",
            "remaining",
            "percentage",
            "status"
        )

        self.budget_table = ttk.Treeview(
            overview_frame,
            columns=columns,
            show="headings",
            height=8
        )

        headings = {
            "category": "Category",
            "budget": "Budget (Rs.)",
            "spent": "Spent (Rs.)",
            "remaining": "Remaining (Rs.)",
            "percentage": "Used (%)",
            "status": "Status"
        }

        for column, heading in headings.items():
            self.budget_table.heading(
                column,
                text=heading
            )

            self.budget_table.column(
                column,
                width=125,
                anchor="center"
            )

        self.budget_table.pack(
            fill="both",
            expand=True
        )

        self.budget_table.bind(
            "<<TreeviewSelect>>",
            self.select_budget
        )

        # Progress details
        self.progress_frame = ttk.LabelFrame(
            self,
            text="Selected Budget Progress",
            padding=15
        )
        self.progress_frame.pack(fill="x", pady=10)

        self.progress_label = ttk.Label(
            self.progress_frame,
            text="Select a budget to view progress."
        )
        self.progress_label.pack(anchor="w")

        self.progress_bar = ttk.Progressbar(
            self.progress_frame,
            orient="horizontal",
            mode="determinate",
            maximum=100
        )
        self.progress_bar.pack(
            fill="x",
            pady=8
        )

        # Action buttons
        action_frame = ttk.Frame(self)
        action_frame.pack(fill="x", pady=10)

        ttk.Button(
            action_frame,
            text="Refresh",
            command=self.refresh_budgets
        ).pack(side="left", padx=5)

        ttk.Button(
            action_frame,
            text="Delete Selected Budget",
            command=self.remove_budget
        ).pack(side="left", padx=5)

        ttk.Button(
            action_frame,
            text="Clear Selection",
            command=self.clear_selection
        ).pack(side="left", padx=5)

    def save_budget(self):

        category = self.category_var.get().strip()
        limit = self.limit_entry.get().strip()
        month = self.month_entry.get().strip()

        if not category or not limit or not month:
            messagebox.showwarning(
                "Missing Information",
                "Please fill in all budget fields."
            )
            return

        try:
            limit = float(limit)

            if limit <= 0:
                raise ValueError

            date.fromisoformat(month + "-01")

            if len(month) != 7:
                raise ValueError

            set_budget(category, limit, month)

            messagebox.showinfo(
                "Success",
                f"{category} budget saved successfully!"
            )

            self.clear_selection()
            self.refresh_budgets()

        except ValueError:
            messagebox.showerror(
                "Invalid Input",
                "Enter a valid positive amount and month in YYYY-MM format."
            )

        except Exception as error:
            messagebox.showerror(
                "Error",
                str(error)
            )

    def refresh_budgets(self):

        month = self.month_entry.get().strip()

        try:
            date.fromisoformat(month + "-01")

            if len(month) != 7:
                raise ValueError

            budgets = get_budget_status(month)

            self.budget_table.delete(
                *self.budget_table.get_children()
            )

            for budget in budgets:

                self.budget_table.insert(
                    "",
                    "end",
                    iid=str(budget["id"]),
                    values=(
                        budget["category"],
                        f'{budget["budget"]:,.2f}',
                        f'{budget["spent"]:,.2f}',
                        f'{budget["remaining"]:,.2f}',
                        f'{budget["percentage"]:.1f}%',
                        budget["status"]
                    )
                )

        except ValueError:
            messagebox.showerror(
                "Invalid Month",
                "Enter month in YYYY-MM format."
            )

        except Exception as error:
            messagebox.showerror(
                "Error",
                str(error)
            )

    def select_budget(self, event=None):

        selected = self.budget_table.selection()

        if not selected:
            return

        self.selected_budget_id = int(selected[0])

        values = self.budget_table.item(
            selected[0],
            "values"
        )

        category = values[0]
        spent = float(values[2].replace(",", ""))
        remaining = float(values[3].replace(",", ""))
        percentage = float(values[4].replace("%", ""))

        self.category_var.set(category)

        self.progress_bar["value"] = min(
            percentage, 100
        )

        self.progress_label.config(
            text=(
                f"{category}: {percentage:.1f}% used | "
                f"Spent: Rs. {spent:,.2f} | "
                f"Remaining: Rs. {remaining:,.2f}"
            )
        )

    def remove_budget(self):

        selected = self.budget_table.selection()

        if not selected:
            messagebox.showwarning(
                "No Selection",
                "Please select a budget to delete."
            )
            return

        budget_id = int(selected[0])

        confirm = messagebox.askyesno(
            "Confirm Delete",
            "Are you sure you want to delete this budget?"
        )

        if confirm:
            delete_budget(budget_id)

            self.clear_selection()
            self.refresh_budgets()

            messagebox.showinfo(
                "Deleted",
                "Budget deleted successfully."
            )

    def clear_selection(self):

        self.selected_budget_id = None

        self.budget_table.selection_remove(
            self.budget_table.selection()
        )

        self.category_var.set("")
        self.limit_entry.delete(0, tk.END)

        self.progress_bar["value"] = 0

        self.progress_label.config(
            text="Select a budget to view progress."
        )
