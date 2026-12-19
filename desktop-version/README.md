# Restaurant Management System (Desktop Version)

The original Tkinter version of the project, kept for reference. The newer Flask website is in the main folder of this repository.

## Features
- Admin window to add menu items with prices
- Order window with quantities, automatic bill calculation and order history
- Command-line tool (`change.py`) to view, rename and delete menu items

## Technologies Used
Python, Tkinter, SQLite

## How to Run
1. Open a terminal in this folder (`desktop-version`).
2. Run `python database.py` once to create any missing tables.
3. Run `python main.py`.

To edit the menu from the terminal, run `python change.py`. On Windows you can use `py` instead of `python`.

## Project Files
- `main.py`: main window
- `admin.py`: add menu items
- `order.py`: take orders and generate bills
- `change.py`: edit the menu from the terminal
- `database.py`: create the database tables
- `theme.py`: shared colours and styles
- `main1.py`: a separate Tkinter script that is not used by the other files
- `restaurant.db`: sample database

## About
Maintained by Ruta Doshi. Originally developed as a two-person college mini project.
