import matplotlib.pyplot as plt

from random_walk import RandomWalk


# Keep making new walks, as long as the program is active.
# Sigue realizando nuevas caminatas, mientras el programa esté activo.
while True:
    # Make a random walk.
    # Haz una caminata aleatoria.
    # rw = RandomWalk(50000)
    rw =RandomWalk(5000)
    rw.fill_walk()

    # Plot the points in the walk.
    # Traza los puntos en la caminata.
    plt.style.use('seaborn-v0_8-darkgrid')
    fig, ax = plt.subplots(figsize=(10, 6))
    point_numbers = range(rw.num_points)


    # ax.scatter(rw.x_values, rw.y_values, s=15)
    # ax.scatter(rw.x_values, rw.y_values, c=point_numbers, cmap=plt.cm.Blues,
    #            edgecolors='none', s=1)
    ax.plot(rw.x_values, rw.y_values, linewidth=1)
    
    # Emphasize the first and last points.
    # Enfatice el primer y el último punto.
    ax.scatter(0, 0, c='orange', edgecolors='none', s=150)
    ax.scatter(rw.x_values[-1], rw.y_values[-1], c='purple', edgecolors='none',
               s=150)

    # ax.get_xaxis().set_visible(False)
    # ax.get_yaxis().set_visible(False)

    print(f"Coordenadas Iniciales: x:{rw.x_values[0]}, y:{rw.y_values[0]}")
    print(f"Coordenadas Finales: x:{rw.x_values[-1]}, y:{rw.y_values[-1]}")

    plt.show()

    print(len(rw.x_values))

    keep_running = input("Make another walk? (y/n): ")
    if keep_running == 'n':
        break