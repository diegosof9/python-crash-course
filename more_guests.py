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

print(lista_invitados)

print(f"El invitado {lista_invitados.pop()} aviso que no podrá asistir a la cena.")

print(lista_invitados)

lista_invitados.append(input("Ingrese el nombre del nuevo invitado: ").title())

print(type(lista_invitados))

print(lista_invitados)

for invitado in lista_invitados:
    print(f"\nQuerido(a) {invitado}, se efectuará una cena en mi casa de playa de esta ciudad, con motivo de celebrarse la noche buena, te esperamos!!!")

print(f"A todos los invitados se les informa que tuvimos la oportunidad de conseguir una mesa más grande para la cena de esta noche, por lo que se hará la invitación a más amigos.")

lista_invitados.insert(0, 'paula pulido león'.title())

lista_invitados.append("ramón hernández mercado".title())

mitad_lista_invitados = int(len(lista_invitados) / 2)

print(mitad_lista_invitados)    

lista_invitados.insert(mitad_lista_invitados, "sofía hernández raga".title())

print(f"Lista final de invitados({len(lista_invitados)}): " + str(lista_invitados))

for invitado in lista_invitados:
    print(f"\nQuerido(a) {invitado}, se efectuará una cena en mi casa de playa de esta ciudad, con motivo de celebrarse la noche buena, te esperamos!!!")