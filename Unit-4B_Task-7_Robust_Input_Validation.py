# Robust Input Validation

while True:
    try:
        num = int(input("Enter a positive number: "))

        if num <= 0:
            raise ValueError("Number must be positive")

        print("Valid Number:", num)
        break

    except ValueError as e:
        print("Invalid Input:", e)