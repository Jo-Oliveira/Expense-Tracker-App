from expense import Expense
def main():
    print("Running Expense")
    expense_file_path = "expenses.csv"
    
    
    # Get user input for expense.
    expense = get_user_expenses()
    print(expense)
    # Write their expense to a file.
    save_expense_to_file(expense, expense_file_path)
    # Read file and summarize all expenses.
    summarize_expenses(expense_file_path)
    

def get_user_expenses():
    print("🔥Getting user expenses")
    expense_name = input("Enter expense name: ") 
    expense_amount = float(input("Enter expense amount: ")) 

    expense_categories = [
    "Food 🍔",
    "Home 🏠",
    "Work 💼",
    "Fun 🎉",
    "Misc 🧩"
]

    while True:
        print("Select a category: ")
        for i, category_name in enumerate(expense_categories):
            print(f"    {i + 1} . {category_name}")

        value_range = f"[1 - {len(expense_categories)}]"

        try:
            selected_index = int(input(f"Enter a category number: {value_range}")) - 1
        except ValueError:
            print("The user input doesn't allow strings, only numbers.")
            continue

        if selected_index in range(len(expense_categories)):
            selected_category = expense_categories[selected_index]
            new_expense = Expense(name=expense_name, category=selected_category, amount=expense_amount)
            return new_expense
        else:
            print("Invalid category. Please try again!")


def save_expense_to_file(expense: Expense, expense_file_path):
    print(f"🔥Saving user expenses: {expense} to {expense_file_path}")
    with open(expense_file_path, "a") as f:
        f.write(f"{expense.name},{expense.category},{expense.amount}\n")
    
def summarize_expenses(expense_file_path):
    print("🔥 Summarizing User Expenses")
    with open(expense_file_path, "r") as f:
        lines = f.readlines()
        for line in lines:
            expense_name, expense_category, expense_amount = line.strip().split(",")
            print(expense_name, expense_category, expense_amount)
    
if __name__ == "__main__":
    main()