"""
El objetivo es crear un programa de dispersión
Scatter plot
para visualizar la relación entre ambas variables.
"""
import matplotlib
import numpy as np
import pandas as pd
matplotlib.use('TkAgg')
import matplotlib.pyplot as plt
"""
Diagrama de dispersión => Representa los valores en un plano cartesiano
eje x => años de experiencia
eje y => salario

Usamos dataframe.plot de pandas para crear el diagrama
"""
# Una semilla fija genera los mismos número cada vez
# que se ejecuta el notebook
rng = np.random.default_rng(seed=42)

years = rng.uniform(0,12,size=30).round(1)
salary = 22_000 + 2_600 * years + rng.normal(0, 4_000, size=30)
df = pd.DataFrame({"YearsExperience": years, "Salary": salary.round(-2)})



df.plot(
    kind='scatter',          # Crear un diagrama de dispersión
    x='YearsExperience',    # Eje X (variable independiente)
    y='Salary',             # Eje Y (variable dependiente)
    title='Salario en función de los años de experiencia',
    grid=True,              # Mostrar cuadrícula
    xlabel='Años de experiencia',
    ylabel='Salario'
)

# Para representar una recta de regresión en el gráfico
m, b = np.polyfit(df["YearsExperience"], df["Salary"], 1)

plt.plot(years, m * years + b, color="red")
#
plt.show()
