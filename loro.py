mensaje = input("Dime tu nombre: ")

print(f"Hola {mensaje.title()}!!!\n")

mensaje = "Si nos dices quien eres, podemos personalizar los mensajes que vez."
mensaje += "\n¿Cuál es tu nombre?: "

nombre = input(mensaje)

print(f"Hola, {nombre.title()}\n")

edad = int(input("¿Cuántos años tienes?: "))

print(edad)