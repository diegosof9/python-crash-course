from perro import *

perro_1 = Perro('teo', 6)
perro_2 = Perro('camila', 12)

nombre_perrito = perro_1.nombre.title()
edad_perrito = perro_1.edad

print("\n----------Perro 1----------")

print(f"\nEl nombre de mi perro(a) es {nombre_perrito}.")
print(f"La edad de {nombre_perrito} es de {edad_perrito} años.\n")

perro_1.sentarse()
perro_1.darse_vuelta()

print("\n----------Perro 2----------")

nombre_perrito = perro_2.nombre.title()
edad_perrito = perro_2.edad

print(f"\nEl nombre de mi perro(a) es {nombre_perrito}.")
print(f"La edad de {nombre_perrito} es de {edad_perrito} años.\n")

perro_2.sentarse()
perro_2.darse_vuelta()

print()