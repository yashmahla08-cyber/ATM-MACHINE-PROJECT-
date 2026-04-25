from utils import statement
def show_statement():
    print("\n── TRANSACTION STATEMENT ──")

    if len(statement) == 0:
        print("No transactions yet.")

    else:
        count = 1
        for record in statement:
            print(f"  {count}. {record}")
            count = count + 1

    print("")