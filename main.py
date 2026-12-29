from app.models.user import User
from app.services.auth_service import login

users = [User("admin", "admin@example.com", "admin123", user_id=1, role="admin")]

def adminUserMenu():
    while True:
        print(f"------- Admin Dashboard -------")
        print("1) View All Users \n2) Manage Users \n3) View All Tickets \n4) Manage Tickets \n0) Logout")
        check_choice = input("Please select an option: ")
        if not check_choice.isdigit():
            print("Please enter a valid choice.")
            continue

        choice = check_choice
        if choice == "0":
            print("------- Closing Admin Dashboard -------\n")
            break
        
        elif choice in ("1", "2", "3", "4"):
            print("Coming soon.")
        
        else:
            print("Invalid input. Please select from the above!")
            continue

def userMenu():
    while True:
        print(f"------- User Dashboard -------")
        print("1) Create Support Ticket \n2) View My Tickets \n3) Update My Profile \n0) Logout")
        check_choice = input("Please select an option: ")
        if not check_choice.isdigit():
            print("Please enter a valid choice.")
            continue

        choice = check_choice
        if choice == "0":
            print("------- Closing User Dashboard -------\n")
            break

        elif choice in ("1", "2", "3"):
            print("Coming soon.")
        
        else:
            print("Invalid input. Please select from the above!")
            continue

while True:
    print("------------------- Welcome to IT Helpdesk -------------------")
    print("1) Admin Login \n2) User Registration \n3) User Login \n0) Exit")
    check_choice = input("Please select an option: ")
    if not check_choice.isdigit():
        print("Please enter a valid choice.")
        continue

    choice = check_choice
    if choice == "0":
        print("------------------- Closing Program -------------------")
        break

    elif choice == "1":
        print("------------------- Admin Login -------------------")

        email = input("Enter email: ").lower().strip()
        password = input("Enter password: ")

        authenticated_user = login(users, email, password)
        if authenticated_user is None:
            print("Invalid email or password.")
            continue

        if authenticated_user.role != "admin":
            print("Access Denied!")
            continue

        adminUserMenu()

    elif choice == "2":
        print("------------------- Create Account -------------------")

        username = str(input("Please enter username: ")).lower().strip()
        email = input("Enter email: ").lower().strip()
        password = input("Enter password: ")

        if not username or not email or not password:
            print("All fields are required.")
            continue

        found = False
        for user in users:
            if email == user.email:
                found = True
                break

        if found:
            print("Unable to create account. Please check your details or try again.")
            continue

        new_user = User(username, email, password, user_id=len(users) + 1)
        users.append(new_user)

        print(f"\n------- Account Created ------- \nAccount ID: {new_user.user_id} \nEmail: {new_user.email} \nUsername: {new_user.username}")

    elif choice == "3":
        email = input("Enter email: ").lower().strip()
        password = input("Enter password: ")

        authenticated_user = login(users, email, password)
        if authenticated_user is None:
            print("Invalid email or password.")
            continue

        if authenticated_user.role != "user":
            print("Access Denied!")
            continue

        userMenu()

    else:
        print("Invalid input. Please select from the above!")
        continue