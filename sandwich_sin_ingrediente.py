sandwich_orden = ['jamón','huevo','jamón','pollo','jamón']

print(f"Quitando el ingrediente de jamón")

while 'jamón' in sandwich_orden:

    sandwich_orden.remove('jamón')

for sandwich in sandwich_orden:

    print(sandwich)

print(sandwich_orden)