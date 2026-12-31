from die import Die
from plotly.graph_objs import Bar, Layout
from plotly import offline


die_1 = Die()
die_2 = Die()
die_3 = Die()


# List Comprehension
# Lista por Comprensión.
results = [die_1.roll() + die_2.roll() + die_3.roll() for roll_num in range(1000)]

# results = []
# for roll_num in range(1000):

#     result = die_1.roll() + die_2.roll() + die_3.roll()
#     # Multiplication.
#     # Multiplicación.
#     # result = die_1.roll() * die_2.roll() * die_3.roll()
#     results.append(result)


# List Comprehension
# Lista por Comprensión.
max_result = die_1.num_sides + die_2.num_sides + die_3.num_sides
frequencies = [results.count(value) for value in range(3, max_result+1)]

# frequencies = []
# max_result = die_1.num_sides + die_2.num_sides + die_3.num_sides
# for value in range(3, max_result+1):

#     frequency = results.count(value)
#     frequencies.append(frequency)

print(frequencies)
print(type(frequencies))
print(len(frequencies))

x_values = list(range(3, max_result+1))
data = [Bar(x=x_values, y=frequencies)]

x_axis_config = {'title': 'Result', 'dtick': 1}
y_axis_config = {'title': 'Frequency of Result'}
my_layout = Layout(title='Results of rolling three six-sided dice 1000 times',
                   xaxis=x_axis_config, yaxis=y_axis_config)
offline.plot({'data':data, 'layout':my_layout}, filename='d6_d6_d6.html')