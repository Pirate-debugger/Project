# Ask the user for the product price
price = float(input("Enter the product price: $"))

# Check if the price is above $100
if price > 100:
    # Apply a 10% discount
    discount = price * 0.10
    final_price = price - discount
    print(f"The price after a 10% discount is: ${final_price:.2f}")
else:
    print(f"The price remains the same: ${price:.2f}")
