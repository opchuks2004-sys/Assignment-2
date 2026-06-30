# I am using this to store today's date for every transaction
today = "29/06/2026"


def create_account(name, initial_balance):

    account = {
        "name": name,
        "balance": initial_balance,
        "transactions": []
    }

    return account


def perform_transaction(account, amount, transaction_type):

    if transaction_type == "deposit":

        account["balance"] += amount
        account["transactions"].append((today, "Deposit", amount))
        print("Deposit successful.")

    elif transaction_type == "withdraw":

        if amount <= account["balance"]:

            account["balance"] -= amount
            account["transactions"].append((today, "Withdrawal", amount))
            print("Withdrawal successful.")

        else:
            print("Insufficient balance. Transaction cancelled.")

    else:
        print("Invalid transaction type.")


def show_transaction_history(account):

    print("\nTRANSACTION HISTORY")
    print("-" * 40)

    if len(account["transactions"]) == 0:
        print("No transactions yet.")

    else:
        for transaction in account["transactions"]:
            print(transaction)


def monthly_summary(account):

    deposits = 0
    withdrawals = 0

    for transaction in account["transactions"]:

        if transaction[1] == "Deposit":
            deposits += transaction[2]

        elif transaction[1] == "Withdrawal":
            withdrawals += transaction[2]

    print("\nMONTHLY SUMMARY")
    print("-" * 40)
    print("Account Name :", account["name"])
    print("Total Deposits :", deposits)
    print("Total Withdrawals :", withdrawals)
    print("Current Balance :", account["balance"])


# Main Program

account = create_account("Okebunachi Precious Chukwudi", 50000)

while True:

    print("\n===== BANK MENU =====")
    print("1. Deposit")
    print("2. Withdraw")
    print("3. Transaction History")
    print("4. Monthly Summary")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":

        amount = float(input("Enter amount to deposit: "))
        perform_transaction(account, amount, "deposit")

    elif choice == "2":

        amount = float(input("Enter amount to withdraw: "))
        perform_transaction(account, amount, "withdraw")

    elif choice == "3":

        show_transaction_history(account)

    elif choice == "4":

        monthly_summary(account)

    elif choice == "5":

        print("Thank you for using my bank simulator.")
        break

    else:
        print("Invalid choice.")