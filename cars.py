cars = ['sofita', 'audi', 'toyota', 'kia', 'porsche']

#Sorting a List Permanently with the sort() Method

""" #El método sort ordena la lista de forma permanente. Si agregamos el argumento reverse=True, lo ordena en forma inversa.
cars.sort(reverse=True)#

print(cars) 

for carro in cars:
    print(carro.title())

print() """

#Sorting a List Temporarily with the sorted() Function

""" print("Here is the original list:")
print(cars)

print("\nHere is the sorted list:")
#El método sorted ordena la lista de forma temporal.
print(sorted(cars,reverse=True))

print("\nHere is the original list again:")
print(cars)

print() """

#Printing a List in Reverse Order

print(cars)

cars.reverse()
print(cars)

cars.reverse()
print(cars)

#Finding the Length of a List

print(f"Total de coches: {str(len(cars))}")

del cars[::]

print(f"Total de coches: {str(len(cars))}")