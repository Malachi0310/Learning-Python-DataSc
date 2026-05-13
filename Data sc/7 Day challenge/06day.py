import seaborn as sns
import matplotlib.pyplot as plt

# Getting the names of all of the seaborn datasets
print(sns.get_dataset_names())

# Load the dataset
df = sns.load_dataset("taxis")

# Dropping missing values
df = df.dropna()

# Display the first five rows of the dataset
# print(df.head())

# Display all of the columns of the dataset
# print(df.info())

# Displaying the dataframes drop off column only
# print(df["dropoff_zone"])

# Filter the dataset by color
# print(df[df["color"] != "yellow"])

# df = df.sort_values("total", ascending=False)

# df = df.groupby("payment")["total"].sum().reset_index()

# print(df)

sns.pairplot(data = df, palette="Set2")
plt.show()