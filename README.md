# Personal Finance Manager

#### Video Demo: https://youtu.be/g_mdpEVtOD8

#### Description:

## About the Project

Personal Finance Manager is a Python program that helps users
keep track of their income and expenses. I chose this project
because managing money is something people do in their everyday
lives, and I wanted to build a program that could help with that.

The program runs in the terminal and uses Rwandan francs (RWF)
as its currency. I wanted to keep the project simple while
using the different Python concepts I learned throughout CS50P.

## Features

The program allows users to:

- Add income.
- Add expenses.
- View transaction history.
- Delete transactions.
- View their current balance.
- Exit the program.

## How the Program Works

When the program starts, it displays a menu where the user can
choose what they want to do by entering a number.

When adding income or an expense, the user enters an amount,
chooses a category, writes a short description, and enters a date.
The program checks the information to make sure it is valid.
For example, the amount cannot be zero or negative, and the date
must be a valid date.

Every transaction has its own ID so that users can easily
identify and delete a specific transaction.

The transaction history shows all the transactions in a table.
I used the tabulate library to make the information easier to
read. I also formatted the amounts with commas.

When deleting a transaction, the program asks the user to confirm
their choice so they do not accidentally delete a transaction.

The current balance is calculated by adding all the income and
expenses separately, then subtracting the total expenses from
the total income.

## Project Files

### project.py

This file contains the main code for the program. It includes
the main function, the menu, and the functions that handle
income, expenses, transaction history, deleting transactions,
and calculating the balance.

It also contains functions for validating user input and
returning to the main menu.

### test_project.py

This file contains the tests for the project. I used pytest
to test three functions: validate_amount, validate_date,
and calculate_balance.

I also used monkeypatch to simulate user input when testing
functions that require input from the terminal.

### requirements.txt

This file contains the external libraries used in the project,
which are tabulate and pytest.

## Design Choices

I used a list to store all the transactions and dictionaries
to store the information for each transaction.

I decided to use numbers as transaction IDs because they are
simple and easy for users to remember and enter.

While working on the project, I noticed that some parts of my
code were repetitive. I created reusable functions to reduce
this repetition and make the code easier to manage.

I decided to keep the program in the terminal because I wanted
to focus more on Python rather than building a user interface.

## Limitations and Future Improvements

The transactions are currently stored in memory, which means
they are lost when the user closes the program.

In the future, I could improve the program by saving transactions
using JSON files or a database. I could also add monthly reports,
budgeting, and a web interface.

## How to Run the Program

Install the required libraries:

    pip install -r requirements.txt

Run the program:

    python project.py

Run the tests:

    pytest test_project.py

## Conclusion

This project helped me practise what I learned throughout CS50P.
I used functions, loops, lists, dictionaries, exception handling,
libraries, and unit testing.

It also helped me understand how to organize a program and
combine different Python concepts to build a working application.
