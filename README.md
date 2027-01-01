

# Personal Expense Tracker

A command-line expense tracking application built using Python. It allows users to record, manage, and analyze their daily expenses, with automatic JSON-based data storage.

## Features

- Add expenses with an amount and category
- View all recorded expenses
- Calculate total spending
- Delete expenses by selecting their number
- View category-wise spending summaries
- Automatically save and load expenses using JSON
- Validate user inputs to prevent common errors

## Technologies Used

- **Python 3**
- **JSON** for persistent data storage
- **Math module** for numeric validation

No external Python libraries are required.

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/personal-expense-tracker.git
```

### 2. Navigate to the project directory

```bash
cd personal-expense-tracker
```

### 3. Run the application

```bash
python3 main.py
```

The application runs directly in your terminal.

## Example Menu

```text
=== PERSONAL EXPENSE TRACKER ===
1. Add Expense
2. View Expenses
3. View Total
4. Delete Expense
5. Category Summary
6. Exit
```

## How It Works

Expenses are stored as dictionaries inside a Python list.

Each expense contains an amount and a category.

The application uses JSON file handling to save expenses between sessions. The `expenses.json` file is automatically created when the first expense is saved.

## Python Concepts Practiced

- Variables and data types
- Lists and dictionaries
- Conditional statements
- Loops
- Functions
- Exception handling
- File handling
- JSON serialization
- Input validation

## Project Scope

This is a beginner-friendly command-line application designed to practice core Python programming concepts.

The application runs locally and does not require an internet connection or database.

## Author

Created by @shubhrawr
