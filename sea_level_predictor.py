import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress
import numpy as np


def draw_plot():
    # Read data from file
    df = pd.read_csv("epa-sea-level.csv")
    df_y2k = df[df["Year"] >= 2000]
    # Create scatter plot
    fig, ax = plt.subplots(figsize=(21, 12))
    ax.scatter(df["Year"],df["CSIRO Adjusted Sea Level"])

    # Create first line of best fit
    resultados = linregress(df["Year"], df["CSIRO Adjusted Sea Level"])
    pendiente = resultados.slope
    inter = resultados.intercept
    x_linea = np.arange(1880, 2051)
    y_linea = pendiente * x_linea + inter
    ax.plot(x_linea,y_linea, color = "red",label = "Linea de Regresion")
    

    # Create second line of best fit
    resultadosy2k = linregress(df_y2k["Year"], df_y2k["CSIRO Adjusted Sea Level"])
    pendientey2k = resultadosy2k.slope
    intery2k = resultadosy2k.intercept
    x_lineay2k = np.arange(1999, 2051)
    y_lineay2k = pendientey2k * x_lineay2k + intery2k
    ax.plot(x_lineay2k, y_lineay2k, color = "green",label = "Linea de Regresion 2000-2050")

    # Add labels and title
    ax.set_title('Rise in Sea Level')
    ax.set_xlabel('Year')
    ax.set_ylabel('Sea Level (inches)')
    ax.legend()
    plt.grid(True)
        
    # Save plot and return data for testing (DO NOT MODIFY)
    plt.savefig('sea_level_plot.png')
    return plt.gca()