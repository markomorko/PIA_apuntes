import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression
     

rng = np.random.default_rng(seed=42)  # a fixed seed draws the same numbers every time the notebook runs
years = rng.uniform(0, 12, size=30).round(1)
salary = 22_000 + 2_600 * years + rng.normal(0, 4_000, size=30)
df = pd.DataFrame({"YearsExperience": years, "Salary": salary.round(-2)})


df.plot(kind='scatter', # Create a scatter plot
        x='YearsExperience', # X-axis (independent variable)
        y='Salary', # Y-axis (dependent variable)
        title='Salary as a function of years of experience',
        grid=True, # Show grid
        xlabel='Years of Experience', # X-axis label
        ylabel='Salary');  # Y-axis label



# Define x as a vector with years of experience data and y as a vector with salary data corresponding to each value of x
x = df['YearsExperience'].to_numpy()  # converts the column into a NumPy array
y = df['Salary'].to_numpy()
     


model = LinearRegression().fit(x.reshape(-1, 1), y)

model_from_dataframe = LinearRegression().fit(df[['YearsExperience']], df['Salary'])
model_from_dataframe.feature_names_in_



m = model.coef_[0] # Slope (coefficient of x)
b = model.intercept_ # Y-intercept

# With these two values, by applying the line formula, we can calculate the predicted value for any value of x
y = m * x + b
     
# matplotlib directly, for a plot with more elements than the previous one
from matplotlib import pyplot as plt

# Plot the actual data (y) and the estimated data (y) as scatter points
plt.scatter(x, y, c='blue', label='Actual data (y)')
plt.scatter(x, y, c='red', label='Estimated data (y)', alpha=0.25) # alpha is the transparency of the points in the scatter function
# Plot the regression line
plt.plot(x, y,  c='red', label=f'Regression line y = {round(m)}x + {round(b)}')

# Draw error lines (lines from the input data to the fitted line)
for xi, yi, yi in zip(x, y, y): # zip() associates elements from the lists into tuples, we unpack and iterate over each trio of elements
    plt.plot([xi, xi], [yi, yi], c='gray', linestyle='--', linewidth=.5) # draws a line from point (xi, yi) to point (xi, ŷi)

plt.xlabel('Years of Experience')  # X-axis label
plt.ylabel('Salary')  # Y-axis label
plt.title('Simple Linear Fit on a Scatter Plot')
plt.legend() # Show legend
plt.grid(True) # Add grid
plt.show() # Display the plot



