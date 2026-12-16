
# User Account Information
user_name = input("Enter your name: ")
user_password = input("Enter your password: ")

account_balance = 0


# Depositing Money
deposit = int(input("Enter amount to deposit: "))

account_balance += deposit

print(f"Your new balance is: {account_balance}")


# Withdrawing Money
cash_to_withdraw = int(input("How much do you need to withdraw?: "))


# Checking Account Balance
if cash_to_withdraw > account_balance:
    print("Insufficient Funds!")

else:
    # Password Verification
    password_check = input("Enter your password: ")

    if user_password == password_check:

        # Processing Withdrawal
        account_balance -= cash_to_withdraw

        print("Successfully withdrawn!")
        print(f"Your current balance is: {account_balance}")

    else:
        print("Wrong password! Withdrawal cancelled.")
