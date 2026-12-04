#  Project 4: Mini Market Basket
# Practice dictionaries and loops.

# Products and prices:


# Ask the user for 3 products.


# Calculate total price.

# Print:

# Your basket: apple, banana, milk
# Total price: 12 TL
# If a product doesn’t exist → print warning.

products = { "apple": 3, "banana": 5, "bread": 2,  "milk": 4 }

total = 0
basket = []

for items in range(1, 4):
    product = input(f"Enter product {items}: ").strip().lower()
    
    if product in products:
        total += products[product]  
        basket.append(product)      
    else:
        print("Warning: Product not found!")


print("Your basket:", ", ".join(basket))
print("Total price:", total, "TL")