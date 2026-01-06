import os

FILE_NAME = "account.txt"

# Create file if it does not exist
if not os.path.exists(FILE_NAME):
    open(FILE_NAME, "w").close()


def create_account():
    acc_no = input("Enter Your Account Number: ").strip()
    name = input("Enter Your Name: ").strip()
    balance = float(input("Enter Initial Balance: "))

    with open(FILE_NAME, "a") as f:
        # Store data in simple CSV format
        f.write(f"{acc_no},{name},{balance}\n")

    print("Account Successfully Created")


def deposit():
    acc_no = input("Enter Your Account Number: ").strip()
    amount = float(input("Enter Deposit Amount: "))

    found = False

    with open(FILE_NAME, "r") as f:
        lines = f.readlines()

    with open(FILE_NAME, "w") as f:
        for line in lines:
            data = line.strip().split(",")

            if data[0] == acc_no:
                data[2] = str(float(data[2]) + amount)
                found = True

            f.write(",".join(data) + "\n")

    if found:
        print("Amount Deposited Successfully")
    else:
        print("Account Not Found")


def withdraw():
    acc_no = input("Enter Your Account Number: ").strip()
    amount = float(input("Enter Withdraw Amount: "))

    found = False

    with open(FILE_NAME, "r") as f:
        lines = f.readlines()

    with open(FILE_NAME, "w") as f:
        for line in lines:
            data = line.strip().split(",")

            if data[0] == acc_no:
                balance = float(data[2])

                if balance >= amount:
                    balance -= amount
                    data[2] = str(balance)
                    print("Withdrawal Successful")
                else:
                    print("Insufficient Balance")

                found = True

            f.write(",".join(data) + "\n")

    if not found:
        print("Account Not Found")


def check_balance():
    acc_no = input("Enter Your Account Number: ").strip()

    with open(FILE_NAME, "r") as f:
        for line in f:
            data = line.strip().split(",")

            if data[0] == acc_no:
                print(f"Name: {data[1]}")
                print(f"Balance: ₹{data[2]}")
                return

    print("Account Not Found")


def menu():
    while True:
        print("\n----- BANK MANAGEMENT SYSTEM -----")
        print("1. Create Account")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Check Balance")
        print("5. Exit")

        choice = input("Enter Your Choice: ").strip()

        if choice == "1":
            create_account()
        elif choice == "2":
            deposit()
        elif choice == "3":
            withdraw()
        elif choice == "4":
            check_balance()
        elif choice == "5":
            print("🙏 Thank you for using Bank System")
            break
        else:
            print("Invalid Choice")


menu()