import os
import tkinter as tk
from tkinter import messagebox
expenses_file = "expenses.txt"
expenses = []
def save_expenses_to_file(expenses):
    """Saves the list of expenses to a file."""
    try:
        with open(expenses_file, "w", encoding="utf-8") as file:
            if len(expenses) == 0:
                file.write("No expenses recorded.\n")
            else:
                file.write(f"{'Expense Name':<25} {'Amount':>12}\n")
                file.write("-" * 38 + "\n")
                total_expenses = 0
                for expense in expenses:
                    total_expenses += expense[1]
                    file.write(f"{expense[0]:<25} ${expense[1]:>11.2f}\n")
                file.write("-" * 38 + "\n")
                file.write(f"{'Total Expenses:':<25} ${total_expenses:>11.2f}\n")
        print(f"Expenses saved to {expenses_file} successfully.")
    except IOError as error:
       messagebox.showerror("File Error", f"Could not save expenses to file:\n{error}")
def menu():
    print("\n ==== Expense Tracker Menu ====")
    print("1. Add Expense")
    print("2. View Expense")
    print("3. Delete Expense")
    print("4. Quit")

def add_expense(expenses):
    expense_name = input("Enter the expense name: ").strip()
    if not expense_name:
        print("Expense name cannot be empty.")
        return
    try:
        expense_amount = float(input("Enter the expense amount: "))
        if expense_amount < 0:
            print("Expense amount cannot be negative.")
            return
    except ValueError:
        print("Invalid input. Please enter a valid number for the expense amount.")
        return
    expenses_record = (expense_name, expense_amount)
    expenses.append(expenses_record)
    print(f"{expense_name} - ${expense_amount:.2f} added successfully.")

def view_expenses(expenses):
    if len(expenses) == 0:
        print("\nNo expenses recorded.")
        return
    print("\n ==== Recorded Expenses ====")
    print(f"{'Expense Name':<25} {'Amount':>12}")
    print("-" * 38)
    total_expenses = 0
    for expense in expenses:
        expense_name = expense[0]
        expense_amount = expense[1]
        total_expenses += expense_amount
        print(f"{expense_name:<25} ${expense_amount:>11.2f}")
    print("-" * 38)
    print(f"{'Total Expenses:':<25} ${total_expenses:>11.2f}")
       
    

def delete_expense(expenses):
   if len(expenses) == 0:
        print("\nNo expenses recorded.")
        return
   target_name = input("Enter the name of the expense to delete: ").strip()
   expense_found = False

   for expense in expenses:
        if expense[0].lower() == target_name.lower():
            expenses.remove(expense)
            expense_found = True
            print(f"'{expense[0]}' has been deleted successfully.")
            break
   if not expense_found:
        print("Expense not found.")

def save_file(expenses):
    file_new = not os.path.exists(expenses_file) or os.path.getsize(expenses_file) == 0
    try:
        with open(expenses_file, "a", encoding="utf-8") as file:
            if file_new:
               file.write("==== Expense Tracker Records ====\n")
            if len(expenses) == 0:
                file.write("No expenses recorded.\n\n")
            else:
                file.write(f"\n{'Expense Name':<25} {'Amount':>12}\n")
                file.write("-" * 38 + "\n")
                total_expenses = 0
                for expense in expenses:
                    total_expenses += expense[1]
                    file.write(f"{expense[0]:<25} ${expense[1]:>11.2f}\n")
                file.write("-" * 38 + "\n")
                file.write(f"{'Total Expenses:':<25} ${total_expenses:>11.2f}\n\n")
        print(f"Expenses saved to {expenses_file} successfully.")
    except IOError as error:
        print(f"Could not save expenses to file: {error}")
def main():
    expenses = []
    user_choice = ""
    while user_choice != "4":
        menu()
        user_choice = input("Enter your choice (1-4): ").strip()
        if user_choice == "1":
            add_expense(expenses)
        elif user_choice == "2":
            view_expenses(expenses)
        elif user_choice == "3":
            delete_expense(expenses)
        elif user_choice == "4":
            save_file(expenses)
            print("Exiting the program. Goodbye!")
        else:
            print("Invalid choice. Please try again.")
if __name__ == "__main__":
    main()

