import numpy as np
n = int(input("Enter number of houses: "))
house_data = []
for i in range(n):
    print("\nEnter details for House", i + 1)
    bedrooms = int(input("Enter number of bedrooms: "))
    area = float(input("Enter house area in sq.ft: "))
    price = float(input("Enter sale price: "))
    house_data.append([bedrooms, area, price])
house_data = np.array(house_data)
selected_houses = house_data[house_data[:, 0] > 4]
if len(selected_houses) > 0:
    average_price = np.mean(selected_houses[:, 2])
    print("\nHouses with more than 4 bedrooms:")
    print(selected_houses)
    print("\nAverage sale price:", average_price)
else:
    print("\nNo houses found with more than 4 bedrooms.")
