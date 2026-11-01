# Expense Tracker

A simple command-line app for recording and reviewing expenses. Expense data is saved locally in `expenses.json`.

## Requirements

- Python 3

## Run

From the project folder, run:

```bash
python main.py --help
```

## Commands

Add an expense:

```bash
python main.py add --description "Lunch" --amount 12.50
```

List all expenses:

```bash
python main.py list
```

Update an expense (provide either or both fields):

```bash
python main.py update --id 1 --description "Dinner" --amount 18.00
```

Delete an expense:

```bash
python main.py delete --id 1
```

Show totals for all expenses, or for a month in the current year:

```bash
python main.py summary
python main.py summary --month 11
```

## Challenge

This project is based on the [Expense Tracker challenge on roadmap.sh](https://roadmap.sh/projects/expense-tracker).
