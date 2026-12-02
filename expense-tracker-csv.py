import csv
from datetime import datetime

FILE = "expenses.csv"
FIELDS = ["date", "category", "description", "amount"]
CATEGORIES = ["Food", "Travel", "Study", "Bills", "Fun"]


def create_file_if_missing():
    """Create expenses.csv with a header row if it does not exist."""
    try:
        open(FILE).close()
    except FileNotFoundError:
        with open(FILE, "w", newline="", encoding="utf-8") as f:
            csv.DictWriter(f, fieldnames=FIELDS).writeheader()


def load_expenses():
    """Return all saved expenses as a list of dictionaries."""
    create_file_if_missing()
    with open(FILE, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def save_expense(row):
    """Add one expense at the end of the CSV file."""
    create_file_if_missing()
    with open(FILE, "a", newline="", encoding="utf-8") as f:
        csv.DictWriter(f, fieldnames=FIELDS).writerow(row)


def ask_date():
    while True:
        text = input("Date (YYYY-MM-DD): ").strip()
        try:
            datetime.strptime(text, "%Y-%m-%d")  # checks the date is real
            return text
        except ValueError:
            print("Invalid date. Example: 2026-12-02")


def ask_category():
    print("Categories:", ", ".join(CATEGORIES))
    while True:
        text = input("Category: ").strip().title()
        if text in CATEGORIES:
            return text
        print("Please choose one from the list.")


def ask_amount():
    while True:
        text = input("Amount: ").strip()
        try:
            amount = float(text)
        except ValueError:
            print("Please enter a number, like 120.50")
            continue
        if amount <= 0:
            print("Amount must be greater than 0.")
            continue
        return amount


def add_expense():
    date = ask_date()
    category = ask_category()
    description = input("Description: ").strip()
    amount = ask_amount()
    save_expense({
        "date": date,
        "category": category,
        "description": description,
        "amount": f"{amount:.2f}",
    })
    print("Expense saved!")


def print_table(rows):
    if not rows:
        print("No expenses found.")
        return
    print(f"{'Date':<12}{'Category':<10}{'Description':<22}{'Amount':>10}")
    print("-" * 54)
    for r in rows:
        print(f"{r['date']:<12}{r['category']:<10}"
              f"{r['description']:<22}{float(r['amount']):>10.2f}")


def filter_expenses():
    rows = load_expenses()
    print("1. Filter by category")
    print("2. Filter by month")
    choice = input("Choice: ").strip()

    if choice == "1":
        category = ask_category()
        print_table([r for r in rows if r["category"] == category])
    elif choice == "2":
        month = input("Month (YYYY-MM): ").strip()
        # the first 7 characters of the date are the year and month
        print_table([r for r in rows if r["date"][:7] == month])
    else:
        print("Invalid choice.")


def show_summary():
    rows = load_expenses()
    if not rows:
        print("No expenses yet.")
        return

    totals = {}
    for r in rows:
        category = r["category"]
        totals[category] = totals.get(category, 0) + float(r["amount"])

    print("\nTotal per category:")
    for category, total in totals.items():
        print(f"{category:<10}{total:>10.2f}")

    print(f"\nGrand total: {sum(totals.values()):.2f}")
    biggest = max(rows, key=lambda r: float(r["amount"]))
    print("Biggest expense:", biggest["description"],
          "-", biggest["amount"], f"({biggest['date']})")


# main menu
while True:
    print("\n1. Add expense")
    print("2. View all expenses")
    print("3. Filter expenses")
    print("4. Summary")
    print("5. Quit")
    choice = input("Enter your choice: ").strip()

    if choice == "1":
        add_expense()
    elif choice == "2":
        print_table(load_expenses())
    elif choice == "3":
        filter_expenses()
    elif choice == "4":
        show_summary()
    elif choice == "5":
        print("Goodbye!")
        break
    else:
        print("Invalid choice. Please enter 1 to 5.")
