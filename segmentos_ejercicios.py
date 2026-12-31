videojuegos = ['metal gear solid 4','the leyend of zelda: the ocarina of time','mario kart 8','mario bros 1','resident evil 3']

print(len(videojuegos))

for videojuego in videojuegos:

    print(videojuego.title())

print("Los primeros tres elementos en la lista son:")

print(videojuegos[:3])

print("Tres elementos del medio de la lista son:")

print(videojuegos[1:4])

print("Los últimos tres elementos de la lista son:")

print(videojuegos[-3:])