import csv
from datetime import datetime

import matplotlib.pyplot as plt


# filename = 'data/sitka_weather_07-2018_simple.csv'
# filename = 'data/sitka_weather_2018_simple.csv'
filename = 'data/death_valley_2018_simple.csv'

with open(filename) as f:

    reader = csv.reader(f)
    header_row = next(reader)
    print(header_row)

    print()

    # print(list(enumerate(header_row)))

    # for index, colomn_header in list(enumerate(header_row)):

    #     print(index, colomn_header)

    # for row in reader:

    #     # print(row[1])
    #     print(f"FECHA: {row[2]},TMAX: {row[5]}")
    #     # print(row)

    # Get dates, and high and low temperatures from this file.
    # Obtenga fechas y altas temparaturas de este archivo.
    dates, highs, lows = [], [], []
    registros_perdidos = 0
    
    for row in reader:
        
        curren_date = datetime.strptime(row[2], '%Y-%m-%d')
        
        try:
            high = int(row[4])
            low = int(row[5])
        except ValueError:
            print(f"Missing data for \nSTATION: {row[0]} \nFECHA: {curren_date}\n")
            registros_perdidos += 1
        else:
            dates.append(curren_date)
            highs.append(high)
            lows.append(low)

    print(f"Registros perdidos: {registros_perdidos}")
    # print(highs)
    # print(len(highs))

    # print(lows)
    # print(len(lows))

    # Plot the high and low temperatures.
    # Trazar las altas y bajas temperaturas.
    plt.style.use('seaborn-v0_8-darkgrid')
    fig, ax = plt.subplots()
    ax.plot(dates, highs, c='red', alpha=0.5)
    ax.plot(dates, lows, c='blue', alpha=0.5)
    plt.fill_between(dates, highs, lows, facecolor='green', alpha=0.1)

    # Format plot.
    # Formato de trama.
    # plt.title("Daily high temperatures, July 2018", fontsize=24)
    # plt.title("Daily high and low temperatures - 2018", fontsize=24)
    title = "Daily high and low temperatures - 2018\nDeath Valley, CA"
    plt.title(title, fontsize=16)
    plt.xlabel('', fontsize=16)
    fig.autofmt_xdate()
    plt.ylabel("Temperature (F)", fontsize=16)
    plt.tick_params(axis='both', which='major', labelsize=16)

    plt.show()