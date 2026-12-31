edad_persona = int(input("Ingresa tu edad: "))

if edad_persona < 2:

    print("Es un bebe")

elif edad_persona < 4:

    print("Es un niño pequeño")

elif edad_persona < 13:

    print("Es un niño")

elif edad_persona < 20:

    print("Es un adolescente")

elif edad_persona < 65:

    print("Es un adulto")

else:

    print("Es un anciano")