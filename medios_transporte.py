medios_transporte_favoritos = ['coche', 'autobús', 'bicicleta', 'avión', 'barco', 'nave espacial']

print(medios_transporte_favoritos)

print(f"Me gusta ese {medios_transporte_favoritos[0]} color negro.")
print(f"Viajo en {medios_transporte_favoritos[1]} todos los días.")
print(f"Me gustaría viajar en {medios_transporte_favoritos[3]}")
print(f"Algún día viajaré en una {medios_transporte_favoritos[-1]}")


medios_transporte_favoritos[0] = 'test'

print(medios_transporte_favoritos)
print(f"Longitud de la lista medios_transporte_favoritos: {str(len(medios_transporte_favoritos))}")