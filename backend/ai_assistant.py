
import os
import json

from dotenv import load_dotenv
from google import genai
from google.genai import types

from backend.intelligence import generate_spending_report


# Load API credentials and model settings from the project .env file.
load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")
MODEL = os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite")


def ask_gemini(question):
    """
    Answer a user's financial question using actual expense report data.
    """

    if not API_KEY:
        return "Gemini API key is missing. Please configure it in your .env file."

    if not question or not question.strip():
        return "Please enter a financial question."

    try:
        # Retrieve actual financial figures from the SQLite database.
        report = generate_spending_report()

        # Send only the report data needed for financial analysis.
        financial_context = {
            "month": report.get("month"),
            "total_income": report.get("total_income"),
            "total_expenses": report.get("total_expenses"),
            "savings": report.get("savings"),
            "savings_rate": report.get("savings_rate"),
            "previous_month_expenses": report.get("previous_month_expenses"),
            "spending_change_percent": report.get("spending_change_percent"),
            "category_totals": report.get("category_totals"),
            "highest_spending_category": report.get("highest_spending_category"),
            "highest_category_amount": report.get("highest_category_amount"),
            "transaction_count": report.get("transaction_count"),
            "insights": report.get("insights"),
        }

        prompt = f"""
You are a helpful personal finance assistant inside an expense tracker.

Use the financial report below to answer the user's question.

Rules:
1. Use only the supplied financial data for factual amounts.
2. Never invent transactions, income, expenses, or savings.
3. If information is unavailable, clearly say so.
4. Explain financial concepts in simple language.
5. Give practical, realistic suggestions.
6. Use Indian Rupees (₹) for monetary amounts.
7. Do not claim to be a certified financial advisor.

FINANCIAL REPORT:
{json.dumps(financial_context, indent=2, default=str)}

USER QUESTION:
{question.strip()}
"""

        client = genai.Client(api_key=API_KEY)

        response = client.models.generate_content(
            model=MODEL,
            contents=prompt,
            config=types.GenerateContentConfig(
                temperature=0.2,
                max_output_tokens=500,
            ),
        )

        if response.text:
            return response.text.strip()

        return "Gemini returned an empty response. Please try again."

    except Exception as error:
        return (
            "Unable to generate an AI response.\n\n"
            f"Error: {error}"
        )
