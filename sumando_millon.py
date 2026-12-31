uno_millon = [numero for numero in range(1,1000001)]

print(min(uno_millon))

print(max(uno_millon))

print(sum(uno_millon))

lista_numeros = uno_millon

suma_millon = 0

for numero in lista_numeros:

    suma_millon += numero

print(suma_millon)