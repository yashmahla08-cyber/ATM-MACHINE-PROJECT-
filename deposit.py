from utils import balance
from utils import statement

def deposit():
    print("\n── DEPOSIT ──")
    amount = int(input("Enter amount to deposit: ₹"))

    if amount <= 0:
        print(" Amount must be greater than 0!")

    else:
        balance[0] = balance[0] + amount
        statement.append(f"Deposited : ₹{amount}  | Balance: ₹{balance[0]}")
        print(f"₹{amount} deposited successfully!")
