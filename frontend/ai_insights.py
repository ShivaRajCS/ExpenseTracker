
import tkinter as tk
from tkinter import ttk

from backend.intelligence import generate_spending_report
from backend.anomaly_detector import detect_spending_anomalies


class AIInsights(ttk.Frame):

    def __init__(self, parent):
        super().__init__(parent, padding=20)

        self.create_widgets()
        self.refresh_insights()

    def create_widgets(self):
        title = ttk.Label(
            self,
            text="AI Expense Intelligence",
            font=("Arial", 20, "bold")
        )
        title.pack(anchor="w", pady=(0, 15))

        self.summary_frame = ttk.LabelFrame(
            self,
            text="Monthly Financial Summary",
            padding=15
        )
        self.summary_frame.pack(fill="x", pady=10)

        self.summary_label = ttk.Label(
            self.summary_frame,
            text="Loading financial report...",
            font=("Arial", 11),
            justify="left"
        )
        self.summary_label.pack(anchor="w")

        self.insights_frame = ttk.LabelFrame(
            self,
            text="Financial Insights",
            padding=15
        )
        self.insights_frame.pack(fill="x", pady=10)

        self.insights_label = ttk.Label(
            self.insights_frame,
            text="",
            font=("Arial", 10),
            justify="left"
        )
        self.insights_label.pack(anchor="w")

        self.anomaly_frame = ttk.LabelFrame(
            self,
            text="Unusual Spending Detection",
            padding=15
        )
        self.anomaly_frame.pack(fill="both", expand=True, pady=10)

        self.anomaly_text = tk.Text(
            self.anomaly_frame,
            height=8,
            wrap="word",
            font=("Arial", 10),
            state="disabled"
        )
        self.anomaly_text.pack(fill="both", expand=True)

        refresh_button = ttk.Button(
            self,
            text="Refresh AI Insights",
            command=self.refresh_insights
        )
        refresh_button.pack(anchor="e", pady=10)

    def refresh_insights(self):
        report = generate_spending_report()
        anomalies = detect_spending_anomalies()

        summary = (
            f"Month: {report['month']}\n"
            f"Total Income: Rs. {report['total_income']:,.2f}\n"
            f"Total Expenses: Rs. {report['total_expenses']:,.2f}\n"
            f"Savings: Rs. {report['savings']:,.2f}\n"
            f"Savings Rate: {report['savings_rate']:.2f}%\n"
            f"Highest Spending Category: "
            f"{report['highest_spending_category'] or 'None'}"
        )

        self.summary_label.config(text=summary)

        insight_text = "\n".join(
            f"• {insight}"
            for insight in report["insights"]
        )

        self.insights_label.config(
            text=insight_text or "No financial insights available."
        )

        self.anomaly_text.config(state="normal")
        self.anomaly_text.delete("1.0", tk.END)

        if anomalies:
            for anomaly in anomalies:
                self.anomaly_text.insert(
                    tk.END,
                    f"⚠ {anomaly['message']}\n\n"
                )
        else:
            self.anomaly_text.insert(
                tk.END,
                "No unusual spending detected.\n"
                "More transaction history will improve detection."
            )

        self.anomaly_text.config(state="disabled")
