
import tkinter as tk
from tkinter import ttk

from frontend.smart_alerts import SmartAlerts
from frontend.dashboard import Dashboard
from frontend.analytics import Analytics
from frontend.ai_insights import AIInsights
from frontend.budget_manager import BudgetManager


class ExpenseTrackerApp:

    def __init__(self, root):

        self.root = root

        self.root.title("AI Expense Intelligence System")
        self.root.geometry("1200x750")
        self.root.minsize(950, 600)

        self.root.configure(bg="#F4F6F9")

        self.create_header()
        self.create_tabs()

    def create_header(self):

        header = tk.Frame(
            self.root,
            bg="#1E293B",
            height=75
        )

        header.pack(fill="x")
        header.pack_propagate(False)

        title = tk.Label(
            header,
            text="AI EXPENSE INTELLIGENCE SYSTEM",
            font=("Arial", 20, "bold"),
            bg="#1E293B",
            fg="white"
        )

        title.pack(
            side="left",
            padx=25,
            pady=20
        )

    def create_tabs(self):

        self.notebook = ttk.Notebook(self.root)

        self.notebook.pack(
            fill="both",
            expand=True,
            padx=15,
            pady=15
        )

        # Dashboard
        dashboard_frame = tk.Frame(
            self.notebook,
            bg="#F4F6F9"
        )

        self.notebook.add(
            dashboard_frame,
            text="Dashboard"
        )

        self.dashboard = Dashboard(
            dashboard_frame
        )

        # Analytics
        analytics_frame = tk.Frame(
            self.notebook,
            bg="#F4F6F9"
        )

        self.notebook.add(
            analytics_frame,
            text="Analytics"
        )

        self.analytics = Analytics(
            analytics_frame
        )

        # AI Insights
        ai_frame = tk.Frame(
            self.notebook,
            bg="#F4F6F9"
        )

        self.notebook.add(
            ai_frame,
            text="AI Insights"
        )

        self.ai_insights = AIInsights(
            ai_frame
        )

        self.ai_insights.pack(
            fill="both",
            expand=True
        )

        # Budget Management
        budget_frame = tk.Frame(
            self.notebook,
            bg="#F4F6F9"
        )

        self.notebook.add(
            budget_frame,
            text="Budget Management"
        )

        self.budget_manager = BudgetManager(
            budget_frame
        )

        self.budget_manager.pack(
            fill="both",
            expand=True
        )

        # Smart Financial Alerts Tab
        alerts_frame = ttk.Frame(self.notebook)
        self.notebook.add(
            alerts_frame,
            text="Smart Alerts"
        )

        self.smart_alerts = SmartAlerts(alerts_frame)


def main():

    root = tk.Tk()

    app = ExpenseTrackerApp(root)

    root.mainloop()


if __name__ == "__main__":
    main()

