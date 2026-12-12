# AI Predictions Feature - Development Branchs

import tkinter as tk
from tkinter import ttk
import threading

from backend.intelligence import generate_spending_report
from backend.anomaly_detector import detect_spending_anomalies
from backend.ai_assistant import ask_gemini


class AIInsights(ttk.Frame):

    def __init__(self, parent):
        super().__init__(parent, padding=20)

        self.create_widgets()
        self.refresh_insights()

    def create_widgets(self):

        # Main title
        title = ttk.Label(
            self,
            text="AI Expense Intelligence",
            font=("Arial", 20, "bold")
        )
        title.pack(anchor="w", pady=(0, 15))

        # Monthly financial summary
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

        # Financial insights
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

        # Anomaly detection
        self.anomaly_frame = ttk.LabelFrame(
            self,
            text="Unusual Spending Detection",
            padding=15
        )
        self.anomaly_frame.pack(fill="x", pady=10)

        self.anomaly_text = tk.Text(
            self.anomaly_frame,
            height=5,
            wrap="word",
            font=("Arial", 10),
            state="disabled"
        )
        self.anomaly_text.pack(fill="both", expand=True)

        # Gemini AI assistant
        self.chat_frame = ttk.LabelFrame(
            self,
            text="Gemini Financial Assistant",
            padding=15
        )
        self.chat_frame.pack(fill="both", expand=True, pady=10)

        instruction = ttk.Label(
            self.chat_frame,
            text="Ask questions about your income, expenses, savings and spending habits.",
            font=("Arial", 10)
        )
        instruction.pack(anchor="w", pady=(0, 10))

        # Example questions
        examples_frame = ttk.Frame(self.chat_frame)
        examples_frame.pack(fill="x", pady=(0, 10))

        examples = [
            "Where am I spending the most?",
            "How can I save more money?",
            "Analyze my monthly expenses."
        ]

        for question in examples:
            button = ttk.Button(
                examples_frame,
                text=question,
                command=lambda q=question: self.set_question(q)
            )
            button.pack(side="left", padx=(0, 5), pady=3)

        # User question input
        self.question_entry = ttk.Entry(
            self.chat_frame,
            font=("Arial", 11)
        )
        self.question_entry.pack(
            fill="x",
            pady=5,
            ipady=6
        )

        self.question_entry.bind(
            "<Return>",
            lambda event: self.ask_question()
        )

        # Ask button
        self.ask_button = ttk.Button(
            self.chat_frame,
            text="Ask Gemini",
            command=self.ask_question
        )
        self.ask_button.pack(anchor="e", pady=5)

        # AI response area
        response_label = ttk.Label(
            self.chat_frame,
            text="Gemini Response",
            font=("Arial", 11, "bold")
        )
        response_label.pack(anchor="w", pady=(10, 5))

        self.response_text = tk.Text(
            self.chat_frame,
            height=10,
            wrap="word",
            font=("Arial", 10),
            state="disabled"
        )
        self.response_text.pack(fill="both", expand=True)

        # Refresh analytics
        refresh_button = ttk.Button(
            self,
            text="Refresh Financial Insights",
            command=self.refresh_insights
        )
        refresh_button.pack(anchor="e", pady=10)

    def set_question(self, question):

        self.question_entry.delete(0, tk.END)
        self.question_entry.insert(0, question)

        self.ask_question()

    def ask_question(self):

        question = self.question_entry.get().strip()

        if not question:
            self.show_response("Please enter a financial question.")
            return

        self.ask_button.config(
            state="disabled",
            text="Gemini is thinking..."
        )

        self.show_response("Analyzing your financial data...")

        # Run API request in background.
        thread = threading.Thread(
            target=self.run_gemini,
            args=(question,),
            daemon=True
        )
        thread.start()

    def run_gemini(self, question):

        try:
            answer = ask_gemini(question)

        except Exception as error:
            answer = f"Unable to contact Gemini.\n\n{error}"

        # Update Tkinter widgets on the main thread.
        self.after(
            0,
            lambda: self.finish_gemini(answer)
        )

    def finish_gemini(self, answer):

        self.show_response(answer)

        self.ask_button.config(
            state="normal",
            text="Ask Gemini"
        )

    def show_response(self, response):

        self.response_text.config(state="normal")

        self.response_text.delete("1.0", tk.END)

        self.response_text.insert(
            tk.END,
            response
        )

        self.response_text.config(state="disabled")

    def refresh_insights(self):

        try:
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
                        f"Warning: {anomaly['message']}\n\n"
                    )
            else:
                self.anomaly_text.insert(
                    tk.END,
                    "No unusual spending detected.\n"
                    "More transaction history will improve detection."
                )

            self.anomaly_text.config(state="disabled")

        except Exception as error:
            self.summary_label.config(
                text=f"Unable to load financial report: {error}"
            )





# import tkinter as tk
# from tkinter import ttk

# from backend.intelligence import generate_spending_report
# from backend.anomaly_detector import detect_spending_anomalies


# class AIInsights(ttk.Frame):

#     def __init__(self, parent):
#         super().__init__(parent, padding=20)

#         self.create_widgets()
#         self.refresh_insights()

#     def create_widgets(self):
#         title = ttk.Label(
#             self,
#             text="AI Expense Intelligence",
#             font=("Arial", 20, "bold")
#         )
#         title.pack(anchor="w", pady=(0, 15))

#         self.summary_frame = ttk.LabelFrame(
#             self,
#             text="Monthly Financial Summary",
#             padding=15
#         )
#         self.summary_frame.pack(fill="x", pady=10)

#         self.summary_label = ttk.Label(
#             self.summary_frame,
#             text="Loading financial report...",
#             font=("Arial", 11),
#             justify="left"
#         )
#         self.summary_label.pack(anchor="w")

#         self.insights_frame = ttk.LabelFrame(
#             self,
#             text="Financial Insights",
#             padding=15
#         )
#         self.insights_frame.pack(fill="x", pady=10)

#         self.insights_label = ttk.Label(
#             self.insights_frame,
#             text="",
#             font=("Arial", 10),
#             justify="left"
#         )
#         self.insights_label.pack(anchor="w")

#         self.anomaly_frame = ttk.LabelFrame(
#             self,
#             text="Unusual Spending Detection",
#             padding=15
#         )
#         self.anomaly_frame.pack(fill="both", expand=True, pady=10)

#         self.anomaly_text = tk.Text(
#             self.anomaly_frame,
#             height=8,
#             wrap="word",
#             font=("Arial", 10),
#             state="disabled"
#         )
#         self.anomaly_text.pack(fill="both", expand=True)

#         refresh_button = ttk.Button(
#             self,
#             text="Refresh AI Insights",
#             command=self.refresh_insights
#         )
#         refresh_button.pack(anchor="e", pady=10)

#     def refresh_insights(self):
#         report = generate_spending_report()
#         anomalies = detect_spending_anomalies()

#         summary = (
#             f"Month: {report['month']}\n"
#             f"Total Income: Rs. {report['total_income']:,.2f}\n"
#             f"Total Expenses: Rs. {report['total_expenses']:,.2f}\n"
#             f"Savings: Rs. {report['savings']:,.2f}\n"
#             f"Savings Rate: {report['savings_rate']:.2f}%\n"
#             f"Highest Spending Category: "
#             f"{report['highest_spending_category'] or 'None'}"
#         )

#         self.summary_label.config(text=summary)

#         insight_text = "\n".join(
#             f"• {insight}"
#             for insight in report["insights"]
#         )

#         self.insights_label.config(
#             text=insight_text or "No financial insights available."
#         )

#         self.anomaly_text.config(state="normal")
#         self.anomaly_text.delete("1.0", tk.END)

#         if anomalies:
#             for anomaly in anomalies:
#                 self.anomaly_text.insert(
#                     tk.END,
#                     f"⚠ {anomaly['message']}\n\n"
#                 )
#         else:
#             self.anomaly_text.insert(
#                 tk.END,
#                 "No unusual spending detected.\n"
#                 "More transaction history will improve detection."
#             )

#         self.anomaly_text.config(state="disabled")
