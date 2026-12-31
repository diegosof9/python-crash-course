import json

from plotly.graph_objs import Scattergeo, Layout
from plotly import offline


# Explore the structure of the data.
# Explora la estructura de los datos.
# filename = 'data/eq_data_1_day_m1.json'
filename = 'data/eq_data_30_day_m1.json'
with open(filename) as f:

    all_eq_data = json.load(f)

all_eq_dicts = all_eq_data['features']
print(len(all_eq_dicts))
# print(all_eq_dicts)

mags, lons, lats, hover_texts = [], [], [], []
for eq_dict in all_eq_dicts:

    mag = eq_dict['properties']['mag']
    lon = eq_dict['geometry']['coordinates'][0]
    lat = eq_dict['geometry']['coordinates'][1]
    title = eq_dict['properties']['title']
    mags.append(mag)
    lons.append(lon)
    lats.append(lat)
    hover_texts.append(title)

print(mags[0:10])
# print(len(mags))
print(lons[0:5])
print(lats[:5])

# Map the earthquakes.
# Mapear los terremotos.
# data = [Scattergeo(lon=lons, lat=lats)]
data = [{
    'type': 'scattergeo',
    'lon': lons,
    'lat': lats,
    'text': hover_texts,
    'marker': {
        'size': [5*mag for mag in mags],
        'color': mags,
        'colorscale': 'Cividis',
        'reversescale': True,
        'colorbar': {'title': 'Magnitude'},
    },
}]
my_layout = Layout(title='Globlal Eartquakes')

fig = {'data': data, 'layout': my_layout}
offline.plot(fig, filename='data/global_eartquakes.html')
    
readable_file = 'data/readable_eq_data.json'
with open(readable_file, 'w') as f:

    json.dump(all_eq_data, f, indent=4)

num = 2
bandera = False

max_num = float("inf")
print(type(max_num))

print(max_num)

if num >= max_num:

    bandera = True

print(bandera)