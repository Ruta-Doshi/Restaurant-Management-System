# Restaurant Management System (Flask)

A web application for managing a restaurant menu, taking orders and generating printable bills.

## Features
- Dashboard with today's orders, revenue and recent orders
- New order screen with a live running total
- Printable bill for every order
- Order history
- Menu management: add, edit and delete items, with input validation

## Technologies Used
Python, Flask, SQLite, HTML, CSS, JavaScript

## How to Run
1. Install Python 3.
2. Open a terminal in the project folder and run `pip install -r requirements.txt`.
3. Run `python app.py` (on Windows you can use `py app.py`).
4. Open http://127.0.0.1:5000 in your browser.

The database file `restaurant.db` is created automatically on first run.

## Project Files
- `app.py`: routes, database queries and validation
- `templates/`: HTML pages
- `static/style.css`: styling
- `restaurant.db`: SQLite database

## About
Maintained by Ruta Doshi. Originally developed as a two-person college mini project; rebuilt as a web application.
