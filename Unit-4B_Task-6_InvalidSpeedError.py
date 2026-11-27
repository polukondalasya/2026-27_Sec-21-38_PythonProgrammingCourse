# Invalid Speed Error

class InvalidSpeedError(Exception):
    pass

speed = int(input("Enter speed: "))

try:
    if speed < 0:
        raise InvalidSpeedError("Speed cannot be negative")

    print("Valid Speed:", speed)

except InvalidSpeedError as e:
    print("Error:", e)