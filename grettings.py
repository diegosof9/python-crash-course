nombres_familia = ['diego armando', 'sofía']

mensaje = "bienvenido(a) a nuestra plaforma."
contador_mensajes = 0

print()

for nombre in nombres_familia:

    print(f"{nombre.title()} {mensaje}")
    contador_mensajes += 1

print(f"\nSe desplegaron un total de {str(contador_mensajes)} mensajes\n")

print(f"{nombres_familia[0].title()} bienvenido(a) a nuestra plaforma.")
print(f"{nombres_familia[2].capitalize()} bienvenido(a) a nuestra plaforma.")