nombres_usuarios = ['sofía', 'admin', 'diego', 'maricela', 'paula']

print()

#nombres_usuarios.clear()

if nombres_usuarios:

    for usuario in nombres_usuarios:

        if usuario == 'admin':

            print(f"Bienvenido {usuario}, le gustaría ver un informe de estatus")
    
        else:

            print(f"Hola {usuario}, gracias por iniciar sesión de nuevo")

else:

    print("Necesitamos encontrar algunos usuarios")

print()