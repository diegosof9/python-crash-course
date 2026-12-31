jugadores = ['sofía', "maricela", 'diego armando', 'juan ramón', "ramón"]

print(jugadores[2:4])

# rebanada_uno = jugadores[:3]

# print(rebanada_uno)

numero_jugador = 1

print(jugadores)

print("\nAquí están los primeros tres jugadores de mi equipo:")

for nombre in jugadores[2:4]:

    print(f"Jugador {numero_jugador}: {nombre.title()}")

    numero_jugador += 1

print(f"\nTotal de jugadores en el equipo: {len(jugadores)}\n")