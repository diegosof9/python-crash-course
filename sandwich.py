sandwich_orden = ['jamón','huevo','pollo']

sandwich_hechos = []

while sandwich_orden:

    sandwiches = sandwich_orden.pop()

    print(f"Los sandwich de {sandwiches} son muy ricos.")

    sandwich_hechos.append(sandwiches)

for sandwich in sandwich_hechos:

    print(sandwich)

print(sandwich_orden)