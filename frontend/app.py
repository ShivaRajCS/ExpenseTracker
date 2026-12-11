

import tkinter as tk
from tkinter import ttk

from frontend.dashboard import Dashboard
from frontend.analytics import Analytics
from frontend.ai_insights import AIInsights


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

        notebook = ttk.Notebook(self.root)

        notebook.pack(
            fill="both",
            expand=True,
            padx=15,
            pady=15
        )

        dashboard_frame = tk.Frame(
            notebook,
            bg="#F4F6F9"
        )

        analytics_frame = tk.Frame(
            notebook,
            bg="#F4F6F9"
        )

        ai_frame = tk.Frame(
            notebook,
            bg="#F4F6F9"
        )

        notebook.add(
            dashboard_frame,
            text="Dashboard"
        )

        notebook.add(
            analytics_frame,
            text="Analytics"
        )

        notebook.add(
            ai_frame,
            text="AI Insights"
        )

        self.dashboard = Dashboard(
            dashboard_frame
        )

        self.analytics = Analytics(
            analytics_frame
        )

        self.ai_insights = AIInsights(
            ai_frame
        )
        self.ai_insights.pack(
            fill="both",
            expand=True
        )


def main():

    root = tk.Tk()

    app = ExpenseTrackerApp(root)

    root.mainloop()


if __name__ == "__main__":
    main()


# import tkinter as tk
# from tkinter import ttk

# from frontend.dashboard import Dashboard
# from frontend.analytics import Analytics


# class ExpenseTrackerApp:

#     def __init__(self, root):

#         self.root = root

#         self.root.title("Personal Expense Tracker")
#         self.root.geometry("1200x750")
#         self.root.minsize(950, 600)

#         self.root.configure(bg="#F4F6F9")

#         self.create_header()
#         self.create_tabs()

#     def create_header(self):

#         header = tk.Frame(
#             self.root,
#             bg="#1E293B",
#             height=75
#         )

#         header.pack(fill="x")
#         header.pack_propagate(False)

#         title = tk.Label(
#             header,
#             text="PERSONAL EXPENSE TRACKER",
#             font=("Arial", 20, "bold"),
#             bg="#1E293B",
#             fg="white"
#         )

#         title.pack(
#             side="left",
#             padx=25,
#             pady=20
#         )

#     def create_tabs(self):

#         notebook = ttk.Notebook(self.root)

#         notebook.pack(
#             fill="both",
#             expand=True,
#             padx=15,
#             pady=15
#         )

#         dashboard_frame = tk.Frame(
#             notebook,
#             bg="#F4F6F9"
#         )

#         analytics_frame = tk.Frame(
#             notebook,
#             bg="#F4F6F9"
#         )

#         notebook.add(
#             dashboard_frame,
#             text="Dashboard"
#         )

#         notebook.add(
#             analytics_frame,
#             text="Analytics"
#         )

#         self.dashboard = Dashboard(
#             dashboard_frame
#         )

#         self.analytics = Analytics(
#             analytics_frame
#         )


# def main():

#     root = tk.Tk()

#     app = ExpenseTrackerApp(root)

#     root.mainloop()


# if __name__ == "__main__":
#     main()


