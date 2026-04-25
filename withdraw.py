from utils import balance
from utils import statement
def withdraw():
    print("\n── WITHDRAWAL ──")
    amount = int(input("Enter amount to withdraw: ₹"))

    if amount <= 0:
        print(" Amount must be greater than 0!")

    elif amount > balance[0]:
        print(" Insufficient balance!")

    else:
        balance[0] = balance[0] - amount
        statement.append(f"Withdrawn : ₹{amount}  | Balance: ₹{balance[0]}")
        print(f" ₹{amount} withdrawn successfully!")
