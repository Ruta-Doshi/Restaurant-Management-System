import sqlite3

conn = sqlite3.connect("restaurant.db")
cur = conn.cursor()

while True:

    print("\n===== ADMIN PANEL =====")

    print("1. Add Item")
    print("2. View Menu")
    print("3. Change ID")
    print("4. Change Item Name")
    print("5. Delete Item")
    print("6. Exit")

    choice = int(input("Enter your choice: "))

    # ADD ITEM
    if choice == 1:

        item = input("Enter item name: ")
        price = int(input("Enter price: "))

        cur.execute(
            "INSERT INTO menu(item_name, price) VALUES(?, ?)",
            (item, price)
        )

        conn.commit()

        print("Item added successfully!")

    # VIEW MENU
    elif choice == 2:

        cur.execute("SELECT * FROM menu")
        data = cur.fetchall()

        print("\n----- MENU ITEMS -----")

        for row in data:
            print(row)

    # CHANGE ID
    elif choice == 3:

        old_id = int(input("Enter current ID: "))
        new_id = int(input("Enter new ID: "))

        cur.execute(
            "UPDATE menu SET id = ? WHERE id = ?",
            (new_id, old_id)
        )

        conn.commit()

        print("ID updated successfully!")

    # CHANGE ITEM NAME
    elif choice == 4:

        old_name = input("Enter old item name: ")
        new_name = input("Enter new item name: ")

        cur.execute(
            "UPDATE menu SET item_name = ? WHERE item_name = ?",
            (new_name, old_name)
        )

        conn.commit()

        print("Item name updated successfully!")

    # DELETE ITEM
    elif choice == 5:

        item = input("Enter item name to delete: ")

        cur.execute(
            "DELETE FROM menu WHERE item_name = ?",
            (item,)
        )

        conn.commit()

        print("Item deleted successfully!")

    # EXIT
    elif choice == 6:

        print("Exiting Admin Panel...")
        break

    else:
        print("Invalid choice!")

conn.close()