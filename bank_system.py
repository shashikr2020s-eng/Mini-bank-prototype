from bank_data import users, accounts, admin


# =========================
# INPUT FUNCTION
# =========================

def getint(prompt="Enter : "):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Invalid input. Numbers only.")


# =========================
# PIN VERIFICATION
# =========================

def verify_pin(user):

    if user["blocked"]:
        print("Your account is blocked.")
        return False

    for i in range(3):

        pin = getint("Enter PIN : ")

        if pin == user["Pin"]:
            return True

        print("Wrong PIN")

    print("Too many failed attempts.")
    user["blocked"] = True

    return False


# =========================
# LOGIN
# =========================

def login():

    username = input("Enter username : ").lower()

    if username not in users:
        print("User not found")
        return None

    user = users[username]

    ac = input("Enter account number : ")

    if ac != user["account"]:
        print("Wrong account number")
        return None

    if verify_pin(user):
        print(f"Welcome {user['name']}")
        return user

    return None


# =========================
# CHECK BALANCE
# =========================

def check_balance(user):

    print("Current Balance :", user["balance"])


# =========================
# HISTORY
# =========================

def show_history(user):

    if not user["history"]:
        print("No transaction history.")
        return

    for i in user["history"]:
        print(i)


# =========================
# PAYMENT
# =========================

def make_payment(user):

    ac = input("Enter receiver account number : ")

    if ac not in accounts:
        print("Account not found")
        return

    receiver = accounts[ac]

    if receiver == user:
        print("Cannot send money to yourself")
        return

    amount = getint("Enter amount : ")

    if amount <= 0:
        print("Invalid amount")
        return

    if amount > user["balance"]:
        print("Insufficient balance")
        return

    if verify_pin(user):

        user["balance"] -= amount
        receiver["balance"] += amount

        user["history"].append(
            f"Sent {amount} to {receiver['name']}"
        )

        receiver["history"].append(
            f"Received {amount} from {user['name']}"
        )

        print("Payment successful")


# =========================
# REQUEST DEPOSIT
# =========================

def request_deposit(user):

    amount = getint("Enter amount to deposit : ")

    if amount <= 0:
        print("Invalid amount")
        return

    request = {
        "type": "deposit",
        "user": user,
        "amount": amount
    }

    admin["requests"].append(request)

    print("Deposit request sent to admin.")


# =========================
# REQUEST WITHDRAWAL
# =========================

def request_withdrawal(user):

    amount = getint("Enter amount to withdraw : ")

    if amount <= 0:
        print("Invalid amount")
        return

    if amount > user["balance"]:
        print("Insufficient balance")
        return

    request = {
        "type": "withdraw",
        "user": user,
        "amount": amount
    }

    admin["requests"].append(request)

    print("Withdrawal request sent to admin.")


# =========================
# CHANGE PIN
# =========================

def change_pin(user):

    if not verify_pin(user):
        return

    new_pin = getint("Enter new PIN : ")
    confirm = getint("Confirm new PIN : ")

    if new_pin != confirm:
        print("PIN mismatch")
        return

    user["Pin"] = new_pin

    user["history"].append("PIN changed")

    print("PIN changed successfully")


# =========================
# ADMIN ADD USER
# =========================

def add_user():

    name = input("Enter name : ").lower()

    if name in users:
        print("User already exists")
        return

    account = input("Enter account number : ")

    if account in accounts:
        print("Account already exists")
        return

    pin = getint("Create PIN : ")

    balance = getint("Enter opening balance : ")

    new_user = {
        "name": name.title(),
        "account": account,
        "Pin": pin,
        "balance": balance,
        "history": [],
        "blocked": False,
        "status": "User"
    }

    users[name] = new_user
    accounts[account] = new_user

    print("User created successfully")


# =========================
# ADMIN REQUEST PANEL
# =========================

def admin_panel():

    if not admin["requests"]:
        print("No pending requests")
        return

    for index, req in enumerate(admin["requests"]):

        print("\n====================")
        print("Request Number :", index)
        print("Type :", req["type"])
        print("User :", req["user"]["name"])
        print("Amount :", req["amount"])

    choice = getint("\nEnter request number : ")

    if choice >= len(admin["requests"]):
        print("Invalid request")
        return

    req = admin["requests"][choice]

    print("1. Approve")
    print("2. Reject")

    action = getint("Enter choice : ")

    user = req["user"]
    amount = req["amount"]

    if action == 1:

        if req["type"] == "deposit":

            user["balance"] += amount

            user["history"].append(
                f"Deposit approved : +{amount}"
            )

            print("Deposit approved")

        elif req["type"] == "withdraw":

            user["balance"] -= amount

            user["history"].append(
                f"Withdrawal approved : -{amount}"
            )

            print("Withdrawal approved")

    elif action == 2:

        user["history"].append(
            f"{req['type']} request rejected"
        )

        print("Request rejected")

    admin["requests"].pop(choice)


# =========================
# USER MENU
# =========================

def user_menu(user):

    while True:

        print("\n====== MENU ======")

        print("1. Check Balance")
        print("2. Deposit Request")
        print("3. Withdrawal Request")
        print("4. Make Payment")
        print("5. Change PIN")
        print("6. Transaction History")

        if user["status"] == "Admin":
            print("7. Admin Panel")
            print("8. Add User")
            print("9. Logout")
        else:
            print("7. Logout")

        choice = getint("Enter choice : ")

        if choice == 1:
            check_balance(user)

        elif choice == 2:
            request_deposit(user)

        elif choice == 3:
            request_withdrawal(user)

        elif choice == 4:
            make_payment(user)

        elif choice == 5:
            change_pin(user)

        elif choice == 6:
            show_history(user)

        elif choice == 7 and user["status"] == "Admin":
            admin_panel()

        elif choice == 8 and user["status"] == "Admin":
            add_user()

        elif (
            choice == 9 and user["status"] == "Admin"
        ) or (
            choice == 7 and user["status"] == "User"
        ):

            print("Logged out")
            break

        else:
            print("Invalid choice")