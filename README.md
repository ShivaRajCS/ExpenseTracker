# Personal Expense Tracker

A desktop-based Personal Expense Tracker built with Python, Tkinter, SQLite, and Matplotlib.

## Features

- Add and delete income and expense transactions.
- Store transaction records using SQLite.
- Search transactions by title.
- Filter by category, transaction type, and date range.
- Dashboard with income, expenses, and balance summaries.
- Visual analytics with pie charts and bar charts.
- Export transaction records to CSV.
- Automated unit tests for transaction operations.

## Tech Stack

- Python
- Tkinter
- SQLite
- Matplotlib
- CSV
- unittest

## Project Structure

```text
ExpenseTracker/
├── assets/
├── backend/
│   ├── analytics.py
│   ├── database.py
│   ├── exporter.py
│   └── transactions.py
├── database/
├── frontend/
│   ├── analytics.py
│   ├── app.py
│   └── dashboard.py
├── tests/
│   └── test_transactions.py
├── main.py
├── requirements.txt
└── README.md
```

## Installation

1. Clone the repository.
2. Install dependencies:

```bash
py -m pip install -r requirements.txt
```

3. Run the application:

```bash
py -m main
```

## Run Tests

```bash
py -m unittest discover -v
```

## Purpose

This project demonstrates practical Python application development, database integration, GUI development, data visualization, CSV handling, and automated testing.