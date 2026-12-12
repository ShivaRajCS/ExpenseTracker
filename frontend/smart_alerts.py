
import tkinter as tk
from tkinter import ttk, messagebox
from datetime import date, datetime

from backend.alerts import generate_smart_alerts


class SmartAlerts:

    def __init__(self, parent):
        self.parent = parent

        self.create_interface()
        self.refresh_alerts()

    def create_interface(self):
        heading = ttk.Label(
            self.parent,
            text="Smart Financial Alerts",
            font=("Arial", 20, "bold")
        )
        heading.pack(anchor="w", padx=20, pady=(20, 5))

        subtitle = ttk.Label(
            self.parent,
            text="Monitor budget risks, unusual spending and savings opportunities.",
            font=("Arial", 10)
        )
        subtitle.pack(anchor="w", padx=20, pady=(0, 15))

        controls = ttk.Frame(self.parent)
        controls.pack(fill="x", padx=20, pady=5)

        ttk.Label(
            controls,
            text="Month (YYYY-MM):"
        ).pack(side="left")

        self.month_entry = ttk.Entry(controls, width=12)
        self.month_entry.pack(side="left", padx=8)
        self.month_entry.insert(
            0, date.today().strftime("%Y-%m")
        )

        ttk.Button(
            controls,
            text="Refresh Alerts",
            command=self.refresh_alerts
        ).pack(side="left", padx=5)

        # Summary section
        summary = ttk.LabelFrame(
            self.parent,
            text="Monthly Summary",
            padding=12
        )
        summary.pack(fill="x", padx=20, pady=12)

        self.spending_label = ttk.Label(
            summary,
            text="Total Spending: Rs.0.00",
            font=("Arial", 12, "bold")
        )
        self.spending_label.pack(anchor="w", pady=3)

        self.critical_label = ttk.Label(
            summary,
            text="Critical Alerts: 0",
            font=("Arial", 11)
        )
        self.critical_label.pack(anchor="w", pady=3)

        self.warning_label = ttk.Label(
            summary,
            text="Warnings: 0",
            font=("Arial", 11)
        )
        self.warning_label.pack(anchor="w", pady=3)

        # Alerts table
        alerts_frame = ttk.LabelFrame(
            self.parent,
            text="Detected Alerts",
            padding=10
        )
        alerts_frame.pack(
            fill="both", expand=True, padx=20, pady=8
        )

        columns = (
            "level",
            "category",
            "message",
            "recommendation"
        )

        self.alert_tree = ttk.Treeview(
            alerts_frame,
            columns=columns,
            show="headings",
            height=9
        )

        self.alert_tree.heading("level", text="Severity")
        self.alert_tree.heading("category", text="Category")
        self.alert_tree.heading("message", text="Alert")
        self.alert_tree.heading(
            "recommendation", text="Recommendation"
        )

        self.alert_tree.column("level", width=90)
        self.alert_tree.column("category", width=110)
        self.alert_tree.column("message", width=300)
        self.alert_tree.column("recommendation", width=350)

        scrollbar = ttk.Scrollbar(
            alerts_frame,
            orient="vertical",
            command=self.alert_tree.yview
        )

        self.alert_tree.configure(
            yscrollcommand=scrollbar.set
        )

        self.alert_tree.pack(
            side="left", fill="both", expand=True
        )
        scrollbar.pack(side="right", fill="y")

        self.alert_tree.tag_configure(
            "Critical", foreground="red"
        )
        self.alert_tree.tag_configure(
            "Warning", foreground="darkorange"
        )

        # Savings recommendations
        recommendations_frame = ttk.LabelFrame(
            self.parent,
            text="Potential Savings Opportunities",
            padding=10
        )
        recommendations_frame.pack(
            fill="x", padx=20, pady=(5, 15)
        )

        self.recommendations_text = tk.Text(
            recommendations_frame,
            height=4,
            wrap="word",
            font=("Arial", 10),
            state="disabled"
        )
        self.recommendations_text.pack(
            fill="x", expand=True
        )

    def refresh_alerts(self):
        month = self.month_entry.get().strip()

        try:
            datetime.strptime(month, "%Y-%m")
            report = generate_smart_alerts(month)

        except ValueError:
            messagebox.showerror(
                "Invalid Month",
                "Enter the month in YYYY-MM format."
            )
            return

        except Exception as error:
            messagebox.showerror(
                "Alert Error",
                f"Unable to generate alerts:\n{error}"
            )
            return

        # Update summary
        self.spending_label.config(
            text=(
                f"Total Spending: "
                f"Rs.{report['total_spending']:,.2f}"
            )
        )

        self.critical_label.config(
            text=f"Critical Alerts: {report['critical_count']}"
        )

        self.warning_label.config(
            text=f"Warnings: {report['warning_count']}"
        )

        # Clear old alerts
        for item in self.alert_tree.get_children():
            self.alert_tree.delete(item)

        # Display new alerts
        for alert in report["alerts"]:
            self.alert_tree.insert(
                "",
                "end",
                values=(
                    alert["level"],
                    alert["category"],
                    alert["message"],
                    alert["recommendation"]
                ),
                tags=(alert["level"],)
            )

        if not report["alerts"]:
            self.alert_tree.insert(
                "",
                "end",
                values=(
                    "Normal",
                    "-",
                    "No budget warnings or unusual spending detected.",
                    "Continue monitoring your monthly expenses."
                )
            )

        # Update savings recommendations
        self.recommendations_text.config(state="normal")
        self.recommendations_text.delete("1.0", "end")

        if report["recommendations"]:
            for item in report["recommendations"]:
                self.recommendations_text.insert(
                    "end",
                    "• " + item["message"] + "\n"
                )
        else:
            self.recommendations_text.insert(
                "end",
                "Add expense transactions to generate savings suggestions."
            )

        self.recommendations_text.config(state="disabled")
