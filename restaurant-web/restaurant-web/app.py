import os
import sqlite3
from flask import Flask, render_template, request, redirect, url_for, flash, g, abort

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB = os.path.join(BASE_DIR, "restaurant.db")

app = Flask(__name__)
app.secret_key = "change-this-in-real-deployments"


def get_db():
    if "db" not in g:
        g.db = sqlite3.connect(DB)
        g.db.row_factory = sqlite3.Row
    return g.db


@app.teardown_appcontext
def close_db(_):
    db = g.pop("db", None)
    if db is not None:
        db.close()


def init_db():
    """Create tables if missing; works with the database from the desktop version."""
    db = sqlite3.connect(DB)
    db.execute("""CREATE TABLE IF NOT EXISTS menu(
        id INTEGER PRIMARY KEY AUTOINCREMENT, item_name TEXT, price INTEGER)""")
    db.execute("""CREATE TABLE IF NOT EXISTS orders(
        id INTEGER PRIMARY KEY AUTOINCREMENT, items TEXT,
        order_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP)""")
    if "total" not in [r[1] for r in db.execute("PRAGMA table_info(orders)")]:
        db.execute("ALTER TABLE orders ADD COLUMN total INTEGER")
    db.execute("""CREATE TABLE IF NOT EXISTS order_items(
        id INTEGER PRIMARY KEY AUTOINCREMENT, order_id INTEGER,
        name TEXT, price INTEGER, qty INTEGER)""")
    db.commit()
    db.close()


def valid_price(text):
    return text.isdecimal() and 0 < int(text) <= 100000

@app.route("/orders/<int:order_id>/delete", methods=["POST"])
def delete_order(order_id):
    db = get_db()
    db.execute("DELETE FROM order_items WHERE order_id = ?", (order_id,))
    db.execute("DELETE FROM orders WHERE id = ?", (order_id,))
    db.commit()
    flash(f"Order #{order_id} deleted.", "ok")
    return redirect(url_for("orders"))
@app.route("/")
def dashboard():
    db = get_db()
    stats = db.execute(
        """SELECT COUNT(*) AS n, COALESCE(SUM(total), 0) AS revenue FROM orders
           WHERE date(order_time) = date('now', 'localtime')""").fetchone()
    menu_count = db.execute("SELECT COUNT(*) FROM menu").fetchone()[0]
    recent = db.execute(
        "SELECT id, items, total, order_time FROM orders ORDER BY id DESC LIMIT 5").fetchall()
    return render_template("dashboard.html", stats=stats, menu_count=menu_count, recent=recent)


@app.route("/order", methods=["GET", "POST"])
def new_order():
    db = get_db()
    menu = db.execute("SELECT id, item_name, price FROM menu ORDER BY item_name").fetchall()
    if request.method == "POST":
        lines, total = [], 0
        for item in menu:
            qty = request.form.get(f"qty_{item['id']}", "0").strip()
            if not qty.isdecimal() or int(qty) > 50:
                flash(f"Enter a quantity between 0 and 50 for {item['item_name'].strip()}.", "error")
                return redirect(url_for("new_order"))
            if int(qty) > 0:
                lines.append((item["item_name"].strip(), item["price"], int(qty)))
                total += item["price"] * int(qty)
        if not lines:
            flash("Add at least one item to place an order.", "error")
            return redirect(url_for("new_order"))
        summary = ", ".join(f"{n} x {q} = Rs. {p * q}" for n, p, q in lines)
        cur = db.execute("INSERT INTO orders(items, total) VALUES (?, ?)", (summary, total))
        db.executemany("INSERT INTO order_items(order_id, name, price, qty) VALUES (?, ?, ?, ?)",
                       [(cur.lastrowid, n, p, q) for n, p, q in lines])
        db.commit()
        return redirect(url_for("bill", order_id=cur.lastrowid))
    return render_template("order.html", menu=menu)


@app.route("/bill/<int:order_id>")
def bill(order_id):
    db = get_db()
    order = db.execute("SELECT * FROM orders WHERE id = ?", (order_id,)).fetchone()
    if order is None:
        abort(404)
    lines = db.execute("SELECT name, price, qty FROM order_items WHERE order_id = ?",
                       (order_id,)).fetchall()
    return render_template("bill.html", order=order, lines=lines)


@app.route("/orders")
def orders():
    rows = get_db().execute(
        "SELECT id, items, total, order_time FROM orders ORDER BY id DESC").fetchall()
    return render_template("orders.html", orders=rows)


@app.route("/menu")
def menu_page():
    items = get_db().execute("SELECT id, item_name, price FROM menu ORDER BY item_name").fetchall()
    return render_template("menu.html", items=items)


@app.route("/menu/add", methods=["POST"])
def add_item():
    name = request.form.get("name", "").strip()
    price = request.form.get("price", "").strip()
    if not name or not valid_price(price):
        flash("Enter an item name and a price above 0.", "error")
    else:
        db = get_db()
        db.execute("INSERT INTO menu(item_name, price) VALUES (?, ?)", (name, int(price)))
        db.commit()
        flash(f"{name} added to the menu.", "ok")
    return redirect(url_for("menu_page"))


@app.route("/menu/<int:item_id>/update", methods=["POST"])
def update_item(item_id):
    name = request.form.get("name", "").strip()
    price = request.form.get("price", "").strip()
    if not name or not valid_price(price):
        flash("Enter an item name and a price above 0.", "error")
    else:
        db = get_db()
        db.execute("UPDATE menu SET item_name = ?, price = ? WHERE id = ?",
                   (name, int(price), item_id))
        db.commit()
        flash(f"{name} updated.", "ok")
    return redirect(url_for("menu_page"))


@app.route("/menu/<int:item_id>/delete", methods=["POST"])
def delete_item(item_id):
    db = get_db()
    db.execute("DELETE FROM menu WHERE id = ?", (item_id,))
    db.commit()
    flash("Item removed from the menu.", "ok")
    return redirect(url_for("menu_page"))


if __name__ == "__main__":
    init_db()
    app.run(debug=True)
