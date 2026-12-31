import matplotlib.pyplot as plt

""" x_values = [1, 2, 3, 4, 5]
y_values = [1, 4, 9, 16, 25] """
x_values = range(1, 1001)
y_values = [x**2 for x in x_values]

plt.style.use('seaborn-v0_8-darkgrid')
fig, ax = plt.subplots()
# ax.scatter(2, 4, s=200)
# ax.scatter(x_values, y_values, c='green', s=10)
# ax.scatter(x_values, y_values, color=(1.0, 0.5, 0), s=10)
ax.scatter(x_values, y_values, c=y_values, cmap=plt.cm.GnBu, s=10)


# Set chart title and label axes.
# Establecer el título del gráfico y los ejes de etiquetas.
ax.set_title("Square Numbers", fontsize=24)
ax.set_xlabel("Value", fontsize=14)
ax.set_ylabel("Square of Value", fontsize=14)

# Set size of tick label.
# Establezca el tamaño de la etiqueta de marca.
ax.tick_params(axis='both', which='major', labelsize=14)

# Set the range for each axis.
# Establecer el rango para cada eje.
ax.axis([0, 1100, 0, 1100000])

plt.show()
# plt.savefig('test_2.png')#, bbox_inches='tight')