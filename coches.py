coches = ['audi','kia','mazda','bmw','volkswagen']

contador_coches = 1

for coche in coches:

    if coche == 'bmw':

        print(f"{contador_coches}.- {coche.upper()}")

    else:

        print(f"{contador_coches}.- {coche.title()}") 

    contador_coches += 1

car = 'bmw'

print(car == 'bmw')

car = 'Audi'

print(car == 'bmw')

print(car == 'audi')

print(car.lower() == 'audi')