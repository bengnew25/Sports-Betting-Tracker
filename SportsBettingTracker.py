# Sports betting tracker
name = input("Enter your name: ")
balance = float(input("Enter your starting balance: $"))
bet = float(input("Enter your bet amount: $"))
odds = float(input("Enter the odds (e.g., 2.5 for 2.5x): "))
result = input("Did you win or lose? (win/lose): ")

if result.lower() == "win":
    balance = balance + bet * (odds - 1)
elif result.lower() == "lose":
    balance = balance - bet
else:
    print("Invalid result entered!")

print(f"\n{name}, your new balance is: ${balance:.2f}")
