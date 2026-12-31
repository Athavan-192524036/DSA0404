import numpy as np
n=int(input("Enter number of car models: "))
fuel_efficiency=[]
for i in range(n):
    efficiency=float(input("Enter fuel efficiency of Car "+str(i+1)+" (MPG): "))
    fuel_efficiency.append(efficiency)
fuel_efficiency=np.array(fuel_efficiency)
average=np.mean(fuel_efficiency)
print("Fuel Efficiency:",fuel_efficiency)
print("Average Fuel Efficiency:",average,"MPG")
car1=float(input("Enter fuel efficiency of first car model: "))
car2=float(input("Enter fuel efficiency of second car model: "))
if car1!=0:
    improvement=((car2-car1)/car1)*100
    print("Percentage Improvement:",improvement,"%")
else:
    print("Percentage improvement cannot be calculated.")