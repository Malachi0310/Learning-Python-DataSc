import seaborn as sns
import matplotlib.pyplot as plt

# print(sns.get_dataset_names())

df = sns.load_dataset("anscombe")
print(df.head())
print(df.info())

df = df.dropna()

# print(df["x"])
# print(df["x"] > 10)

# df = df.sort_values("x", ascending=False)
# print(df)

# df = df.groupby("dataset")["x"].sum()
# print(df)

sns.lineplot(data  = df)
plt.show()