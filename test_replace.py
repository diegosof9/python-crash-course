x = [" sofita", " diego", " maricela", " monchin", ' caro', ' ramón']

orden_lista = 1

for i in x:
    
    print(i.replace(' ',f'{orden_lista}.- ').title())
    orden_lista += 1

""" x = 'sifi'  

print(x.replace('i','s')) """