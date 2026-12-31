alien_0 = {
            'x_coordenada': 15, 
            'y_coordenada': 23,
            'velocidad': 'media'
          }

#print(alien_0['y_coordenada'])

""" for k, v in alien_0.items():

    print(k, end = ': ')
    print(v)

print(alien_0)


for k in alien_0.keys():

    print(k)

for v in alien_0.values():

    print(v) """

print()

print(alien_0)

alien_0['velocidad'] = 'rápido'

print(f"Posición original de la coordenada x: {alien_0['x_coordenada']}")

if alien_0['velocidad'] == 'baja':

    x_incremento = 1

elif alien_0['velocidad'] == 'media':

    x_incremento = 2

else:

    x_incremento = 3

alien_0['x_coordenada'] = alien_0['x_coordenada'] + x_incremento

print(f"Nueva posición de la coordenada x: {alien_0['x_coordenada']}\n")

#Eliminación de pares clave-valor

del alien_0['velocidad']

print(alien_0)