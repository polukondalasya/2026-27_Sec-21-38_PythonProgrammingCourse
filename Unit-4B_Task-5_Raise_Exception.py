# Raise Exception

num = int(input("Enter a number: "))

try:
    if num < 0:
        raise Exception("Negative number is not allowed")
    print("Number:", num)

except Exception as e:
    print("Error:", e)