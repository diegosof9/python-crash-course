def saludo():
    '''Mostrar un saludo simple'''
    print("Hola Mundo!!!")

saludo()

#Función saludo() modificada
def saludo(nombre):

    print(f"Hola {nombre.title()}!!!")

saludo('Sofi')