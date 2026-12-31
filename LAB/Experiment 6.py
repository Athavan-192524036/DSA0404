n=int(input("Enter number of items: "))
prices=[]
quantities=[]
for i in range(n):
    price=float(input("Enter item price: "))
    quantity=int(input("Enter quantity: "))
    prices.append(price)
    quantities.append(quantity)
subtotal=sum(prices[i]*quantities[i] for i in range(n))
discount=float(input("Enter discount percentage: "))
tax=float(input("Enter tax percentage: "))
discount_amount=subtotal*discount/100
amount=subtotal-discount_amount
tax_amount=amount*tax/100
total=amount+tax_amount
print("Subtotal:",subtotal)
print("Discount Amount:",discount_amount)
print("Tax Amount:",tax_amount)
print("Total Cost:",total)