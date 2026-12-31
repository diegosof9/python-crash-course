import matplotlib.pyplot as plt


numero_iterar = 1
input_values = []
numero_cuadrado = numero_iterar ** 2
squares = []

while numero_cuadrado <= 25:

    # if numero_cuadrado != 0:
    input_values.append(numero_iterar)
    numero_iterar += 1
    squares.append(numero_cuadrado)
    numero_cuadrado = numero_iterar ** 2


print(input_values)
print(squares)

plt.style.use('seaborn-v0_8-darkgrid')
fig, ax = plt.subplots()

ax.plot(input_values, squares, linewidth=3)

# Set chart title and label axes.
# Establezca el titulo del gráfico y los ejes de etiquetas.
ax.set_title("Square Numbers", fontsize=25)
ax.set_xlabel("Value", fontsize=12)
ax.set_ylabel("Square of Value", fontsize=12)

# Set size of tick labels.
# Establecer el tamaño de las etiquetas de marca.
ax.tick_params(axis='both', labelsize=8)

plt.show()