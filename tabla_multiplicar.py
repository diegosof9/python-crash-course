numero_usuario = int(input("Ingresa un número para generar su tabla de multiplicar: "))

print(f"\n<<<<<TABLA DE MULTIPLICAR DE {numero_usuario}>>>>>")

for i in range(1,11):

    print(f"{numero_usuario} X {i} = {numero_usuario * i}")

    if i == 10:
        
        print()