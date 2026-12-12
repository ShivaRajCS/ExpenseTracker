# AI Expense Intelligence System

An AI-powered personal finance management application built with Python. Track income and expenses, visualize financial trends, manage monthly budgets, detect unusual spending, and receive personalized financial insights using Google's Gemini AI.

## Features

### 1. Transaction Management
- Add and delete income and expense transactions.
- Organize transactions by category.
- Search and filter financial records.
- Export transaction data to CSV.

### 2. Financial Dashboard
- View total income, expenses, and savings.
- Monitor your overall financial position.
- Get a consolidated overview of your transactions.

### 3. Financial Analytics
- Visualize spending patterns with charts.
- Analyze category-wise expenses.
- Compare financial performance across periods.

### 4. Gemini AI Financial Assistant
- Ask questions about your financial activity.
- Generate personalized spending analysis.
- Receive AI-powered recommendations for saving money.
- Use actual financial summaries as context for AI responses.

### 5. Budget Management
- Set monthly spending limits by category.
- Track actual spending against budgets.
- Monitor remaining budget amounts.
- Identify budgets that need attention.

### 6. Smart Financial Alerts
- Receive alerts when spending approaches a budget limit.
- Identify exceeded budgets.
- Highlight unusual spending patterns.
- Get better visibility into financial risks.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core application development |
| Tkinter | Desktop user interface |
| SQLite | Financial data storage |
| Matplotlib | Data visualization |
| Google Gemini API | AI-powered financial insights |
| Pandas / CSV | Financial data handling |
| Git & GitHub | Version control |

## Project Architecture

```text
ExpenseTracker/
│
├── backend/
│   ├── database.py
│   ├── transactions.py
│   ├── analytics.py
│   ├── exporter.py
│   ├── intelligence.py
│   ├── anomaly_detector.py
│   ├── ai_assistant.py
│   ├── alerts.py
│   ├── budgets.py
│   └── reset_sample_data.py
│
├── frontend/
│   ├── app.py
│   ├── dashboard.py
│   ├── analytics.py
│   ├── ai_insights.py
│   ├── budget_manager.py
│   └── smart_alerts.py
│
├── database/
├── assets/
├── tests/
│
├── main.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation and Setup

### Prerequisites
- Python 3.10 or later
- Git
- Google Gemini API key for AI functionality

### 1. Clone the repository

```bash
git clone https://github.com/ShivaRajCS/ExpenseTracker.git
cd ExpenseTracker
```

### 2. Install dependencies

```bash
py -m pip install -r requirements.txt
```

### 3. Configure Gemini API

Create a `.env` file in the project root directory:

```env
GEMINI_API_KEY=your_api_key_here
GEMINI_MODEL=gemini-3.5-flash-lite
```

Replace `your_api_key_here` with your own Gemini API key.

**Security:** Never commit your `.env` file or expose your API key publicly.

### 4. Run the application

```bash
py -m main
```

The application initializes its SQLite database automatically when launched.

## Application Screenshots

### Dashboard
![Dashboard](assets/screenshots/dashboard.png)

### Analytics
![Analytics](assets/screenshots/analytics.png)

### AI Insights
![AI Insights](assets/screenshots/ai-insights.png)

### Budget Management
![Budget Management](assets/screenshots/budget-management.png)

### Smart Alerts
![Smart Alerts](assets/screenshots/smart-alerts.png)

## Development Goals

- [x] Desktop application foundation
- [x] SQLite transaction management
- [x] Financial dashboard
- [x] Data visualization
- [x] CSV export
- [x] Rule-based financial insights
- [x] Gemini AI integration
- [x] Monthly budget management
- [x] Smart financial alerts
- [ ] Savings goals and progress tracking
- [ ] Advanced predictive spending analytics
- [ ] Improved automated financial recommendations

## Project Purpose

This project demonstrates practical application development using Python, database management, desktop GUI development, data analytics, and generative AI integration.

The objective is to develop an intelligent personal finance platform that helps users understand spending behavior, manage budgets, and make better financial decisions.







## Author

**ShivaRajCS**

GitHub: https://github.com/ShivaRajCS
