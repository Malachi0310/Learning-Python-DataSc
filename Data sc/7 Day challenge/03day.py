import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Find out seaborns built in datasets
print(sns.get_dataset_names())

# Get dataset names
df = sns.load_dataset('planets')

# Drop rows with missing values in the dataset
df = df.dropna()

# Get dataset columns
print(df.info())

# Get the dataset orbital column
print(df['orbital_period'])

# Getting all data from the year 2005
year_filter = df[df['year'] == 2005]
print(year_filter) 

# Calculatig the total distance for each number 
year_filter = year_filter.groupby("number")["distance"].sum()
print(year_filter)

sns.stripplot(data = df)
plt.show()