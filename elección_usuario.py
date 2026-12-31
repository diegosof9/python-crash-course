indicaciones = "\nDime algo, y te lo repetiré."
indicaciones += "\nIngrese 'salir' para finalizar el programa: "

mensaje = ""
mensaje_completo = ""
marcos = 10 * "*"
palabras_ingresadas = 0

while mensaje != 'salir':

    mensaje = input(indicaciones).lower().strip()

    while len(mensaje) == 0:

        print(f"\n{marcos}No ingresaste información, intentalo de nuevo...:D{marcos}")
        mensaje = input(indicaciones).lower().strip()

    if mensaje != 'salir':
        
        mensaje_completo += " " + mensaje
          
    # mensaje = mensaje.strip()
    # print(mensaje + "test")
    # break

    if mensaje != "" and mensaje != 'salir':

        palabras_ingresadas += 1

if len(mensaje_completo) > 0:
    
    print(5 * marcos)
    print("\n"+mensaje_completo.strip().title())
    print(f"Cantidad de palabras ingresadas por el usuario: {palabras_ingresadas}\n")
    print(5 * marcos)

print("Finalizaste la aplicación...\n")
#print(len(mensaje_completo.strip())