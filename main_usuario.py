from clase_usuario import *

usuario_1 = Usuario('sofía', 'hernández', 'raga', 'sofi@gmail.com', 'méxico', 'xalapa')
usuario_2 = Usuario('diego armando', 'hernández', 'hernández', 'diegosof28512@gmail.com', 'méxico')

usuario_1.informacion_usuario()
usuario_1.saluda_usuario()

usuario_2.informacion_usuario()
usuario_2.saluda_usuario()

print()

for i in range(5):
    
    # print(i+1)
    usuario_1.incrementa_intento_accesos()

print(f"Número intentos acceso: {usuario_1.intentos_acceso}")

usuario_1.reinicia_intentos_acceso()

print(usuario_1.intentos_acceso)