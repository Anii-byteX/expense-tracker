# Expense Tracker Backend

A REST API built with Django REST Framework to record and manage daily expenses.

## Features
- Add, view, update and delete expenses
- Manage your own categories
- Token authentication, so users see only their own data
- Search expenses by title or note
- Filter by category and date range
- Spending summary with category totals
- Validation for amount and category ownership

## Tech Stack
Python, Django, Django REST Framework, SQLite

## Setup (Windows)
```
git clone https://github.com/Anii-byteX/expense-tracker.git
cd expense-tracker
python -m venv myenv
myenv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

## API Endpoints
| Method | URL | Use |
|---|---|---|
| POST | `/api/login/` | Get a token |
| GET, POST | `/api/categories/` | List and add categories |
| GET, PUT, PATCH, DELETE | `/api/categories/<id>/` | Manage a category |
| GET, POST | `/api/expenses/` | List and add expenses |
| GET, PUT, PATCH, DELETE | `/api/expenses/<id>/` | Manage an expense |
| GET | `/api/expenses/summary/` | Spending summary |

## Authentication
Send this header with every request after login:
```
Authorization: Token <your_token>
```

## Search and Filter
```
/api/expenses/?search=lunch
/api/expenses/?category=1
/api/expenses/?start=2026-12-01&end=2026-12-26
```

## Sample Expense
```json
{
  "title": "Lunch",
  "amount": "200",
  "category": 1,
  "date": "2026-12-23",
  "note": ""
}
```
