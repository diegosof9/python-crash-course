usuarios_no_confirmados = ['diego','sofi','maricela']
usuarios_confirmados = []

while usuarios_no_confirmados:

    usuario = usuarios_no_confirmados.pop()

    print(f"Verificando usuario: {usuario.title()}")
    usuarios_confirmados.append(usuario)

print(f"\nLos siguientes usuarios han sido confirmados: ")

for usuario_confirmado in usuarios_confirmados:

    print(usuario_confirmado)

print(usuarios_no_confirmados)