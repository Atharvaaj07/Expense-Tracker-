print("Simple_Expense_Application")
def add_expense(expense,amount,expenses_list):
    expenses_list.append((expense, amount))
    print(f"Added expense: {expense} - Amount: Rs{amount}")
def view_expenses(expenses_list):
    if not expenses_list:
        print("No expenses recorded.")
    else:
        print("Expenses:")
        for expense, amount in expenses_list:
            print(f"{expense}: Rs{amount}")
def set_budget(budget):
    print(f"Budget set to Rs{budget}")
    return budget
def compare_expenses(expenses_list,budget):
    total_expense = sum(amount for expense, amount in expenses_list)
    if total_expense > budget:
        print(f"Alert! Total expenses ('Rs{total_expense}') exceed the budget of ('Rs{budget}').")
    else:
        print(f"Total expenses ('Rs{total_expense}') are within the budget of ('Rs{budget}').")
def reset_expenses(expenses_list):
    expenses_list.clear()
    print("All expenses have been reset.Kindly set the expenses within the budget!!!")
def main():
    expenses_list = []
    budget = 0
    while True:
        print("------------------------------------")
        print("1. Set Budget")
        print("2. Add Expenses")
        print("3. View Expenses")
        print("4. Compare Expenses with Budget")
        print("5. Reset Expenses")
        print("6. Exit")
        choice = input("Choose an option (1-6): ")
        if choice == '1':
            budget = int(input("Enter your budget: Rs"))
            budget = set_budget(budget)
        elif choice == '2':
            expense = input("Enter expense name: ")
            amount = int(input("Enter amount: Rs"))
            add_expense(expense, amount, expenses_list)
        elif choice == '3':
            view_expenses(expenses_list)
        elif choice == '4':
            if budget == 0:
                print("Please set a budget first.")
            else:
                compare_expenses(expenses_list, budget)
        elif choice == '5':
            reset_expenses(expenses_list)
        elif choice == '6':
            print("Executed Successfully. \nTHANK YOU!!!")
            break
        else:
            print("Invalid choice. Please try again.")
main()
print("Simple_Expense_Application")
def add_expense(expense,amount,expenses_list):
    expenses_list.append((expense, amount))
    print(f"Added expense: {expense} - Amount: Rs{amount}")
def view_expenses(expenses_list):
    if not expenses_list:
        print("No expenses recorded.")
    else:
        print("Expenses:")
        for expense, amount in expenses_list:
            print(f"{expense}: Rs{amount}")
def set_budget(budget):
    print(f"Budget set to Rs{budget}")
    return budget
def compare_expenses(expenses_list,budget):
    total_expense = sum(amount for expense, amount in expenses_list)
    if total_expense > budget:
        print(f"Alert! Total expenses ('Rs{total_expense}') exceed the budget of ('Rs{budget}').")
    else:
        print(f"Total expenses ('Rs{total_expense}') are within the budget of ('Rs{budget}').")
def reset_expenses(expenses_list):
    expenses_list.clear()
    print("All expenses have been reset.Kindly set the expenses within the budget!!!")
def main():
    expenses_list = []
    budget = 0
    while True:
        print("------------------------------------")
        print("1. Set Budget")
        print("2. Add Expenses")
        print("3. View Expenses")
        print("4. Compare Expenses with Budget")
        print("5. Reset Expenses")
        print("6. Exit")
        choice = input("Choose an option (1-6): ")
        if choice == '1':
            budget = int(input("Enter your budget: Rs"))
            budget = set_budget(budget)
        elif choice == '2':
            expense = input("Enter expense name: ")
            amount = int(input("Enter amount: Rs"))
            add_expense(expense, amount, expenses_list)
        elif choice == '3':
            view_expenses(expenses_list)
        elif choice == '4':
            if budget == 0:
                print("Please set a budget first.")
            else:
                compare_expenses(expenses_list, budget)
        elif choice == '5':
            reset_expenses(expenses_list)
        elif choice == '6':
            print("Executed Successfully. \nTHANK YOU!!!")
            break
        else:
            print("Invalid choice. Please try again.")
main()
