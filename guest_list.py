lista_invitados = []
cantidad_invitados =int(input("¿Cuántos invitados darás de alta?: "))
contador_invitados =  1

while cantidad_invitados > 0:
    lista_invitados.append(input(f"\n¿Cuál es el  nombre de invitado {contador_invitados}?: ").title())
    contador_invitados += 1
    cantidad_invitados -= 1

# Mostrar mensaje para acudir a la cena
for invitado in lista_invitados:
    print(f"\nQuerido(a) {invitado}, se efectuará una cena en mi casa de playa de esta ciudad, con motivo de celebrarse la noche buena, te esperamos!!!")

print("-" * 80)

print(f"Invitados que asistirán a la cena: {len(lista_invitados)}\n")   