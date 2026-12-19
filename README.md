# Restaurant Management System (Flask)

A web application for managing a restaurant menu, taking orders and generating printable bills.

## Features
- Dashboard with today's orders, revenue and recent orders
- New order screen with a live running total
- Printable bill for every order
- Order history, with the option to delete an order
- Menu management: add, edit and delete items, with input validation

## Technologies Used
Python, Flask, SQLite, HTML, CSS, JavaScript

## How to Run
1. Install Python 3.
2. Open a terminal in the project folder (the one containing `app.py`).
3. Run `pip install -r requirements.txt`.
4. Run `python app.py` (on Windows you can use `py app.py`).
5. Open http://127.0.0.1:5000 in your browser.

The database file `restaurant.db` is created automatically on first run, so the menu starts empty. Add your dishes on the **Menu** page.

## Project Files
- `app.py`: routes, database queries and validation
- `templates/`: HTML pages
- `static/style.css`: styling
- `desktop-version/`: the original Tkinter version of this project (see its own README)

## Known Limitations
- There is no login yet, so anyone who can open the site can edit the menu or delete orders. Admin login is a planned improvement.
- It uses a single SQLite file and Flask's development server, so it is meant for local use.

<!--
Screenshots: add your images to a `screenshots` folder, then remove the comment markers around this section.

## Screenshots
![Dashboard](screenshots/dashboard.png)
![New order](screenshots/new-order.png)
![Bill](screenshots/bill.png)
![Menu](screenshots/menu.png)
-->

## About
Maintained by Ruta Doshi. Originally developed as a two-person college mini project; rebuilt as a web application.
