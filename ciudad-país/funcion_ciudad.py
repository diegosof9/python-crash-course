def ciudad_país_formateado(ciudad, pais, población = ''):
    
    if población: 
        
        ubicacion_completa = f"{ciudad}, {pais} - población {población}"
    
    else:

        ubicacion_completa = f"{ciudad}, {pais}"

    return ubicacion_completa.title()

print(ciudad_país_formateado('xalapa', 'méxico'))
print(ciudad_país_formateado('papantla', 'méxico', 180000))