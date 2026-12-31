# import funciones_perfil_usuario
# import funciones_perfil_usuario as fpu
# from funciones_perfil_usuario import perfil_usuario, muestra_datos_usuario
# from funciones_perfil_usuario import *
from funciones_perfil_usuario import perfil_usuario as pu, muestra_datos_usuario as mdu


""" perfil_1 = fpu.perfil_usuario('xalapa', 'ingeniería', 36, nombre_usuario = 'diego armando', apellido_usuario = 'hernández')
perfil_2 = fpu.perfil_usuario('xalapa', 'doctora', nombre_usuario = 'sofía', apellido_usuario = 'hernández') """

""" perfil_1 = funciones_perfil_usuario.perfil_usuario('xalapa', 'ingeniería', 36, nombre_usuario = 'diego armando', apellido_usuario = 'hernández')
perfil_2 = funciones_perfil_usuario.perfil_usuario('xalapa', 'doctora', nombre_usuario = 'sofía', apellido_usuario = 'hernández')

funciones_perfil_usuario.muestra_datos_usuario(perfil_1)
funciones_perfil_usuario.muestra_datos_usuario(perfil_2) """

""" perfil_1 = perfil_usuario('xalapa', 'ingeniería', 36, nombre_usuario = 'diego armando', apellido_usuario = 'hernández')
perfil_2 = perfil_usuario('xalapa', 'doctora', nombre_usuario = 'sofía', apellido_usuario = 'hernández')

muestra_datos_usuario(perfil_1)
muestra_datos_usuario(perfil_2) """

perfil_1 = pu('xalapa', 'ingeniería', 36, nombre_usuario = 'diego armando', apellido_usuario = 'hernández')
perfil_2 = pu('xalapa', 'doctora', nombre_usuario = 'sofía', apellido_usuario = 'hernández')

mdu(perfil_1)
mdu(perfil_2)