from cmath import inf


indicaciones = "\nDime algo, y te lo repetiré."
indicaciones += "\nIngrese 'salir' para finalizar el programa: "

activo = True

while activo:

    mensaje = input(indicaciones)

    if mensaje == 'salir':

        activo = False
    
    else:

        print(mensaje)