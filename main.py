
import mysql.connector

# Database connection
mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Your_password",
    database="expense_tracker"
)

print("Expense Tracker connected successfully!")


# Add expense
def add_expense():
    title = input("Enter expense name: ")

    try:
        amount = float(input("Enter amount: "))
    except ValueError:
        print("Enter a valid amount!")
        return

    if amount <= 0:
        print("Amount must be greater than zero!")
        return

    category = input("Enter category: ")

    cursor = mydb.cursor()

    sql = """
    INSERT INTO expenses (title, amount, category)
    VALUES (%s, %s, %s)
    """

    values = (title, amount, category)

    cursor.execute(sql, values)
    mydb.commit()

    print("Expense added successfully!")
    cursor.close()


# View expenses
def view_expenses():
    cursor = mydb.cursor()

    cursor.execute("SELECT * FROM expenses")

    result = cursor.fetchall()

    if not result:
        print("No expenses found!")
    else:
        for expense in result:
            print(expense)

    cursor.close()


# Calculate total expenses
def total_expenses():
    cursor = mydb.cursor()

    cursor.execute("SELECT SUM(amount) FROM expenses")

    result = cursor.fetchone()

    print("Total Expenses:", result[0] or 0)

    cursor.close()


# Search expenses by category
def search_expenses():
    category = input("Enter category to search: ")

    cursor = mydb.cursor()

    sql = "SELECT * FROM expenses WHERE category = %s"

    cursor.execute(sql, (category,))

    result = cursor.fetchall()

    if not result:
        print("No expenses found in this category!")
    else:
        for expense in result:
            print(expense)

    cursor.close()


# Delete expense
def delete_expense():
    try:
        expense_id = int(input("Enter expense ID to delete: "))
    except ValueError:
        print("Enter a valid expense ID!")
        return

    cursor = mydb.cursor()

    sql = "DELETE FROM expenses WHERE id = %s"

    cursor.execute(sql, (expense_id,))
    mydb.commit()

    if cursor.rowcount > 0:
        print("Expense deleted successfully!")
    else:
        print("Expense ID not found!")

    cursor.close()


# Main menu
try:
    while True:
        print("\n===== EXPENSE TRACKER =====")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Total Expenses")
        print("4. Search by Category")
        print("5. Delete Expense")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_expense()

        elif choice == "2":
            view_expenses()

        elif choice == "3":
            total_expenses()

        elif choice == "4":
            search_expenses()

        elif choice == "5":
            delete_expense()

        elif choice == "6":
            print("Thank you for using Expense Tracker!")
            break

        else:
            print("Invalid choice! Please try again.")

finally:
    mydb.close()
