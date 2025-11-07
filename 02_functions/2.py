def add_item(cart, item, price, quantity=1):

    cart.append({
        "item": item,
        "price": price,
        "quantity": quantity
    })
    return cart

def remove_item(cart, item):
    for x in cart:
        if x == item:
            cart.remove(item)
            return cart
    return cart

def calculate_total(cart):
    total = 0
    for x in cart:
        total += x["price"] * x["quantity"]
    return total

def display(cart):
    
    print(f"Cart: {cart}")
    return cart


def main():
    print("Hello, World!")
    cart = []
    add_item(cart, "Apple", 1.00, 10)
    add_item(cart, "Banana", 0.50, 20)
    add_item(cart, "Cherry", 2.00, 30)
    remove_item(cart, "Banana")
    print(calculate_total(cart))
    display(cart)
    return 0


if __name__ == "__main__":
    main()