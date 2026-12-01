"""
El objetivo es crear un programa de dispersión
Scatter plot
para visualizar la relación entre ambas variables.
"""
import matplotlib
import numpy as np
import pandas as pd

from sklearn.linear_model import LinearRegression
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

"""

df.plot(
    kind='scatter',          # Crear un diagrama de dispersión
    x='YearsExperience',    # Eje X (variable independiente)
    y='Salary',             # Eje Y (variable dependiente)
    title='Salario en función de los años de experiencia',
    grid=True,              # Mostrar cuadrícula
    xlabel='Años de experiencia',
    ylabel='Salario'
)

"""


x =  df['YearsExperience'].to_numpy()
y = df['Salary'].to_numpy()

# LinearRegression.fit() => recibe los valores de las variables independiente y dependiente
# y calcula los valores de los parámetros del modelo que se ajusten mejor a los datos

model =LinearRegression().fit(x.reshape(-1,1),y) # => Ajusta el modelo de regresión lineal
# LinearRegressión también admite regresión lineal múltiple

# Reshape => Transforma el array unidimensional de 30 valores en una matríz
# de 30 filas y una columna.