extraterrestre_0 = {'color': 'verde', 'puntos': 5}
extraterrestre_1 = {'color': 'morado', 'puntos': 10}
extraterrestre_2 = {'color': 'rojo', 'puntos': 15}

lista_extraterrestres = [extraterrestre_0, extraterrestre_1, extraterrestre_2]

for alien in lista_extraterrestres:

    print(alien)

print()

aliens = []

for alien in range(30):
    
    alien_nuevo = {'color': 'verde', 'puntos': 5, 'velocidad': 'lento'}

    aliens.append(alien_nuevo)

for alien in aliens[:5]:

    print(alien)

print(f"\nSe crearon un total de {len(aliens)} extraterrestres.\n")

for alien in aliens[:3]:

    if alien['color'] == 'verde':

        alien['color'] = 'amarillo'
        alien['puntos'] = 10
        alien['velocidad'] = 'medio'

for alien in aliens[0:5]:

    print(alien)

print()

for alien in aliens[:5]:

    if alien['color'] == 'verde':

        alien['color'] = 'amarillo'
        alien['puntos'] = 10
        alien['velocidad'] = 'medio'
    
    elif alien['color'] == 'amarillo':

        alien['color'] = 'rojo'
        alien['puntos'] = 15
        alien['velocidad'] = 'rápido'

for alien in aliens:

    print(alien)

print(f"\nLa flota sigue siendo de {len(aliens)} extraterrestres.\n")