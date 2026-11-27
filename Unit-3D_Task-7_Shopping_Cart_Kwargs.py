# Shopping Cart using kwargs

def shopping_cart(**items):
    total = 0

    for item, price in items.items():
        print(item, ":", price)
        total = total + price

    print("Total Amount:", total)

shopping_cart(
    Apple=50,
    Milk=30,
    Bread=40
)