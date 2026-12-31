lenguajes_favoritos = {
    'sofi': 'c',
    'caro': 'python',
    'diego': 'python',
    'irene': 'ruby', 
    'maricela': 'java',
    'juan ramón': 'c#',
    'sara': 'sql',
}

lista_nombres = ['ramón', 'paula', 'sofi', 'mónica', 'diego']

print()

for nombre in lista_nombres:

    if nombre not in lenguajes_favoritos.keys():

        print(f"{nombre.capitalize()}, aún no has contestado nuestra encuesta, te invitamos a tomarla, muchas gracias!!!.")
    
    else:

        print(f"{nombre.capitalize()}, ya has tomado nuestra encuesta, muchas gracias!!!")

print()