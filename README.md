# Personal Expense and Budget Analyzer

A beginner-friendly, menu-driven Python application for recording personal income and expenses, setting category-wise budgets, viewing financial summaries, and receiving budget alerts.

**Course:** Computational Thinking and Programming  
**Course code:** 2026CSAE100  
**Project type:** Python console application  
**Institution:** Bennett University  
**Section:** 41/42

## Features

- Add income and expense transactions.
- Save transaction records in a CSV file.
- Set or update category-wise budgets.
- Calculate total income, total expenses, remaining balance, and category-wise spending.
- Display a warning when spending exceeds a category budget.
- View transaction history and saved budgets.
- Validate empty categories and invalid, zero, or negative amounts.

## Technology and concepts

- Python 3
- Python standard-library modules: `csv`, `os`, and `datetime`
- Variables, data types, conditional statements, loops, lists, dictionaries, functions/methods, classes, objects, exception handling, and CSV file handling

## Project structure

```text
Personal_Expense_Budget_Analyzer/
├── main.py
├── expenses_data.csv
├── budgets.csv
├── README.md
├── Project_Report_with_Evidence.pdf
├── Project_Report.docx
├── Project_Presentation.pptx
├── .gitignore
└── screenshots/
    ├── 01_Menu_and_Income.png
    ├── 02_Budget_Alert.png
    ├── 03_Financial_Summary.png
    ├── 04_Transaction_History.png
    └── Project_Flowchart.png
```

## Requirements

- Python 3.8 or later
- No third-party Python packages are required.

## How to run

1. Download or clone this repository.
2. Open the project folder in VS Code or a terminal.
3. Run:

   ```bash
   python main.py
   ```

4. Follow the numbered menu shown in the terminal.

The program creates `expenses_data.csv` and `budgets.csv` with their required headers if these files do not exist. Keep the CSV files in the same folder as `main.py` so saved records can be read on later runs.

## Menu options

1. Add income or expense
2. Set or update a category budget
3. View financial summary
4. View all transactions
5. View budgets and budget alerts
6. Exit

## Included sample data

The included CSV files contain demonstration data:

- Income: ₹10,000 (Pocket Money)
- Food expenses: ₹500 + ₹2,800 = ₹3,300
- Food budget: ₹3,000
- Remaining balance: ₹6,700

The sample demonstrates the budget-exceeded warning. You can replace the sample records with your own test entries before demonstrating the application, if required by your instructor.

## Screenshots

### Main menu and income entry

![Main menu and income entry](screenshots/01_Menu_and_Income.png)

### Budget alert

![Budget alert](screenshots/02_Budget_Alert.png)

### Financial summary

![Financial summary](screenshots/03_Financial_Summary.png)

### Transaction history

![Transaction history](screenshots/04_Transaction_History.png)

### Project flowchart

![Project flowchart](screenshots/Project_Flowchart.png)

## Project documents

- [Project report (PDF)](Project_Report_with_Evidence.pdf)
- [Editable project report (DOCX)](Project_Report.docx)
- [Project presentation (PPTX)](Project_Presentation.pptx)

## Limitations

This is an educational, local console application. It does not connect to bank accounts, process payments, authenticate users, or synchronize data online. Do not enter bank passwords, card numbers, or other confidential information.

## Academic note

This repository is intended to document the group's coursework project. All group members should understand the code and be prepared to explain the implementation and their contributions.
