print("Welcome to the Bill Splitter!")

num_people = int(input("How many people? "))

payments = []

for i in range(num_people):
    amount = float(input(f"Enter amount paid by person {i + 1}: "))
    payments.append(amount)

total_bill = sum(payments)
fair_share = total_bill / num_people

print("\n--- Settlement ---")

for i in range(num_people):
    difference = payments[i] - fair_share

    if difference > 0:
        print(f"Person {i + 1} should receive ₦{difference:.2f}")
    elif difference < 0:
        print(f"Person {i + 1} should pay ₦{abs(difference):.2f}")
    else:
        print(f"Person {i + 1} is settled.")