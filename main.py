from bank_system import login, user_menu

print("===== BANK SYSTEM =====")

while True:

    print("\n1. Login")
    print("0. Exit")

    choice = input("Enter choice : ")

    if choice == "1":

        user = login()

        if user:
            user_menu(user)

    elif choice == "0":

        print("Program closed")
        break

    else:
        print("Invalid input")