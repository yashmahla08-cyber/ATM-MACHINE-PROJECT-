from display import checkbalance1
from statement import show_statement
from withdraw import withdraw
from deposit import deposit


print("Welcome to Python ATM 🏧")

def show_menu():
    print("\n")
    print("      ATM MENU        ")
    print("")
    print("  1. Display Balance")
    print("  2. Withdraw Money")
    print("  3. Deposit Money")
    print("  4. View Statement")
    print("  5. Exit")
    print("")

while True:  
    show_menu()   

    choice = input("Enter your choice (1-5): ")

    if choice == "1":
        checkbalance()

    elif choice == "2":
        withdraw()

    elif choice == "3":
        deposit()

    elif choice == "4":
        show_statement()

    elif choice == "5":
        print("\nThank you for using Python ATM. Goodbye!")
        break    

    else:
        print(" Invalid choice! Please enter 1 to 5.")