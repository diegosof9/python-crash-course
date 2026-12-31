import imprimir_funcion_modelos_3D as if3d

modelos_a_imprimir = ['lego', 'cubo', 'vaso', 'control remoto']
modelos_impresos = []

resumir_modelos = if3d.imprime_modelos(modelos_a_imprimir, modelos_impresos)
if3d.resumen_modelos_impresos(resumir_modelos)