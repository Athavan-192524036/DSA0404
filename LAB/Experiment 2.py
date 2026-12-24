
import numpy as np
sales = []
print("Enter prices for 3 products (3 sales each):")
for i in range(3):
    row = []
    print("\nProduct", i + 1)
    for j in range(3):
        price = float(input("Enter price: "))
        row.append(price)
    sales.append(row)
sales = np.array(sales)
average = np.mean(sales)
print("\nSales Data:")
print(sales)
print("\nAverage price of all products:", average)
