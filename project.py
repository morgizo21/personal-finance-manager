## Personal Finance Manager
import sys
import datetime as datetime
from tabulate import tabulate


transaction_id = 0
transactions = []
def main():
    while True:
        menu()

def menu():
    print("""==================================== PERSONAL FINANCE MANAGER MENU ====================================
    1. Add Income
    2. Add Expense
    3. View Transaction History
    4. Delete Transaction
    5. View Current Balance
    6. Exit
    """)

    option = user_option()
    if option == 1:
        add_income()
    if option == 2:
        add_expense()
    if option == 3:
        view_transaction()
    if option == 4:
        delete_transaction()
    if option == 5:
        view_balance()

def validate_amount():
    while True:
        try:
            amount = int(input("Amount (RWF): "))
            if amount <= 0:
                raise ValueError
            return amount
        except ValueError:
            print("Amount must be numeric and greater than zero")

def validate_date():
    while True:
        try:
            date = input("Date (YYYY-MM-DD): ")
            formated_date = datetime.datetime.strptime(date, '%Y-%m-%d')
            result_date = datetime.datetime.strftime(formated_date, '%Y-%m-%d')
            return result_date
        except ValueError:
            print("Date format should be in (YYYY-MM-DD)")

def calculate_balance(total_income, total_expense):
    global transactions

    for transaction in transactions:
        if transaction["Type"] == "income":
            total_income += transaction["Amount (RWF)"]
        elif transaction["Type"] == "expense":
            total_expense += transaction["Amount (RWF)"]

    balance = total_income - total_expense
    print(f"Total Income = {total_income:,} RWF")
    print(f"Total Expense = {total_expense:,} RWF")
    print("---------------------------------------------------------")
    print(f"Current balance: {balance:,} RWF")

    return balance


def view_balance():
    global transactions
    if transactions:
        print("==================== CURRENT BALANCE ====================")
        calculate_balance(total_income = 0, total_expense = 0)
        return_to_menu()

    else:
        print("==================== NO TRANSACTIONS ====================")
        print("Balance = 0")
        return_to_menu()

def return_to_menu():
    while True:
        try:
            return_menu = input("Return to menu? Yes or No? ").lower()
            if return_menu.strip() == "yes":
                return
            elif return_menu.strip() == "no":
                sys.exit()
            else:
                raise ValueError
        except ValueError:
            print("Invalid input")

def delete_transaction():
    global transactions
    if transactions:
        print("==================== DELETE TRANSACTION ====================")

        # Create temporary list so we can format amount to comma style.
        temporary_list = []
        for transaction in transactions:
            temporary_list.append(transaction.copy())

        for transaction in temporary_list:
            transaction['Amount (RWF)'] = f"{transaction['Amount (RWF)']:,}"


        print(tabulate(temporary_list, headers="keys"))

        while True:
            try:
                # create a list of the transaction ids.
                transaction_ids = []

                for transaction in transactions:
                   transaction_ids.append(transaction["Transaction ID"])

                transactionid_delete = int(input("Enter Transaction ID to delete: "))

                if transactionid_delete not in transaction_ids:
                    raise ValueError

                while True:
                    try:
                        confirm = input(f"Are you sure you want to delete transaction {transactionid_delete}? Yes or No? ").lower()

                        if confirm.strip() == "yes":
                            # now that u know the id u wana delete, grab the transactions list, find the dictionary with that transaction id and delete it.
                            for transaction in transactions:
                                if transaction["Transaction ID"] == transactionid_delete:
                                    transactions.remove(transaction)
                            print("Transaction deletion success.")
                            break
                        elif confirm.strip() == "no":
                            print("Transaction deletion cancelled.")
                            break
                        else:
                            raise ValueError
                    except ValueError:
                        print("Invalid input")
                break

            except ValueError:
                print("Value not valid transaction ID")

        return_to_menu()
    else:
        print("==================== NO TRANSACTIONS ====================")
        return_to_menu()

def view_transaction():
    global transactions

    if transactions:
        print("==================== TRANSACTION HISTORY ====================")

        # Create temporary list so we can format amount to comma style.
        temporary_list = []
        for transaction in transactions:
            temporary_list.append(transaction.copy())

        for transaction in temporary_list:
            transaction['Amount (RWF)'] = f"{transaction['Amount (RWF)']:,}"


        print(tabulate(temporary_list, headers="keys"))

        print(f"Total transactions: {len(temporary_list)}")


        return_to_menu()


    elif not transactions:
        print("""
        ==================== TRANSACTION HISTORY ====================
        No transactions found.
        """)
        print(f"Total transactions: {len(transactions)}")
        return_to_menu()

def add_expense():
    print("==================================== ADD EXPENSE ====================================")
    amount = validate_amount()

    print()
    print("""Expense Categories:
    1. Food
    2. Transport
    3. Housing
    4. Education
    5. Healthcare
    6. Entertainment
    7. Shopping
    8. Utilities
    9. Other
    """)
    print()

    while True:
        try:
            choice = int(input("Category: "))

            match choice:
                case 1:
                    category = "Food"
                case 2:
                    category = "Transport"
                case 3:
                    category = "Housing"
                case 4:
                    category = "Education"
                case 5:
                    category = "Healthcare"
                case 6:
                    category = "Entertainment"
                case 7:
                    category = "Shopping"
                case 8:
                    category = "Utilities"
                case 9:
                    category = "Other"
                case _:
                    raise ValueError

            break
        except ValueError:
            print("Category must be an int between 1 and 9.")

    while True:
        try:
            description = input("Description: ").strip()
            if not description:
                raise ValueError
            break
        except ValueError:
            print("Description cannot be empty")

    result_date = validate_date()

    global transaction_id
    transaction_id += 1

    global transactions
    transactions.append({"Transaction ID": transaction_id, "Type": "expense", "Amount (RWF)": amount, "Category": category, "Description": description, "Date": result_date})

    print()

    print(f"""Expense added successfully!
    Transaction ID: {transaction_id}
    Type: Expense
    Amount: {amount:,} RWF
    Category: {category}
    Description: {description}
    Date: {result_date}
    """)

    return_to_menu()


def add_income():
    print("==================================== ADD INCOME ====================================")

    amount = validate_amount()

    print()
    print("""Income Categories:
    1. Salary
    2. Business
    3. Freelancing
    4. Allowance
    5. Gifts
    6. Investments
    7. Other
    """)
    print()

    while True:
        try:
            choice = int(input("Category: "))

            match choice:
                case 1:
                    category = "Salary"
                case 2:
                    category = "Business"
                case 3:
                    category = "Freelancing"
                case 4:
                    category = "Allowance"
                case 5:
                    category = "Gifts"
                case 6:
                    category = "Investments"
                case 7:
                    category = "Other"
                case _:
                    raise ValueError

            break
        except ValueError:
            print("Category must be an int between 1 and 7.")

    while True:
        try:
            description = input("Description: ").strip()
            if not description:
                raise ValueError
            break
        except ValueError:
            print("Description cannot be empty")

    result_date = validate_date()
    global transaction_id
    transaction_id += 1

    global transactions
    transactions.append({"Transaction ID": transaction_id, "Type": "income", "Amount (RWF)": amount, "Category": category, "Description": description, "Date": result_date})

    print()

    print(f"""Income added successfully!
    Transaction ID: {transaction_id}
    Type: Income
    Amount: {amount:,} RWF
    Category: {category}
    Description: {description}
    Date: {result_date}
    """)

    return_to_menu()


def user_option():
    while True:
        try:
            option = int(input("Option? "))
            if option < 1 or option > 6:
                raise ValueError
            if option == 6:
                sys.exit()

            return option
        except ValueError:
            print("Value must be an int between 1 and 6")


if __name__ == "__main__":
    main()
