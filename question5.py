product_name = input("Enter the product name: ")
price = float(input("Enter the product price: "))

if price > 10000:
    discounted_price = price - (price * 0.20)
elif price >= 5000:
    discounted_price = price - (price * 0.10)
else:
    discounted_price = price  # No discount


print(f"The {product_name} now costs {discounted_price:.2f} KES after discount.")