
import tkinter as tk
from tkinter import ttk

from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.ticker import FuncFormatter

from backend.analytics import (
    get_expenses_by_category,
    get_income_expense_totals
)


class Analytics:

    def __init__(self, parent):

        self.parent = parent
        self.parent.configure(bg="#F4F6F9")

        self.create_interface()
        self.refresh_charts()

    def create_interface(self):

        heading = tk.Label(
            self.parent,
            text="Financial Analytics",
            font=("Arial", 22, "bold"),
            bg="#F4F6F9",
            fg="#1E293B"
        )

        heading.pack(anchor="w", pady=15)

        description = tk.Label(
            self.parent,
            text="Understand where your money goes.",
            font=("Arial", 11),
            bg="#F4F6F9",
            fg="#64748B"
        )

        description.pack(anchor="w")

        refresh_button = ttk.Button(
            self.parent,
            text="Refresh Charts",
            command=self.refresh_charts
        )

        refresh_button.pack(anchor="e", pady=10)

        self.chart_frame = tk.Frame(
            self.parent,
            bg="#F4F6F9"
        )

        self.chart_frame.pack(
            fill="both",
            expand=True
        )

    def refresh_charts(self):

        # Remove old charts
        for widget in self.chart_frame.winfo_children():
            widget.destroy()

        # Retrieve database information
        category_data = get_expenses_by_category()
        financial_totals = get_income_expense_totals()

        # Create figure
        figure = Figure(
            figsize=(11, 5.5),
            dpi=100,
            facecolor="#F4F6F9"
        )

        category_axis = figure.add_subplot(121)
        comparison_axis = figure.add_subplot(122)

        # --------------------------------
        # CHART 1: CATEGORY-WISE EXPENSES
        # --------------------------------

        valid_data = [
            (category, amount)
            for category, amount in category_data
            if amount is not None and amount > 0
        ]

        if valid_data:

            categories = [
                item[0] for item in valid_data
            ]

            amounts = [
                item[1] for item in valid_data
            ]

            chart_colors = [
                "#2563EB",
                "#16A34A",
                "#F59E0B",
                "#EF4444",
                "#8B5CF6",
                "#06B6D4",
                "#64748B"
            ]

            wedges, texts, percentages = category_axis.pie(
                amounts,
                colors=chart_colors[:len(categories)],
                autopct="%1.1f%%",
                startangle=90,
                pctdistance=0.75,
                wedgeprops={
                    "edgecolor": "white",
                    "linewidth": 2
                }
            )

            category_axis.legend(
                wedges,
                categories,
                title="Categories",
                loc="center left",
                bbox_to_anchor=(0.95, 0.5)
            )

        else:

            category_axis.text(
                0.5,
                0.5,
                "No expense data available",
                ha="center",
                va="center"
            )

        category_axis.set_title(
            "Expenses by Category",
            fontsize=14,
            fontweight="bold"
        )

        # --------------------------------
        # CHART 2: INCOME VS EXPENSES
        # --------------------------------

        income = financial_totals["Income"]
        expenses = financial_totals["Expense"]

        bars = comparison_axis.bar(
            ["Income", "Expenses"],
            [income, expenses],
            color=["#16A34A", "#EF4444"],
            width=0.55
        )

        comparison_axis.set_title(
            "Income vs Expenses",
            fontsize=14,
            fontweight="bold"
        )

        comparison_axis.set_ylabel("Amount (₹)")

        comparison_axis.yaxis.set_major_formatter(
            FuncFormatter(
                lambda value, position: f"₹{value:,.0f}"
            )
        )

        comparison_axis.grid(
            axis="y",
            alpha=0.2
        )

        comparison_axis.set_axisbelow(True)

        for bar in bars:

            height = bar.get_height()

            comparison_axis.annotate(
                f"₹{height:,.0f}",
                xy=(
                    bar.get_x() + bar.get_width() / 2,
                    height
                ),
                xytext=(0, 5),
                textcoords="offset points",
                ha="center",
                fontsize=9
            )

        # Adjust chart spacing
        figure.tight_layout()

        # Display inside Tkinter
        canvas = FigureCanvasTkAgg(
            figure,
            master=self.chart_frame
        )

        canvas.draw()

        canvas.get_tk_widget().pack(
            fill="both",
            expand=True
        )

