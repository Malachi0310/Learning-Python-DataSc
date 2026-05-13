import seaborn as sns
import matplotlib.pyplot as plt

df = sns.load_dataset("attention")

print(df.head())
print(df.info())

df = df.dropna()

# print(df["score"])

# print(df[df["score"] >= 5])

df = df.sort_values("score", ascending=False)
# print(df)

mean = df.groupby("attention")["score"].mean().reset_index()
print(mean)

# Focused vs divded graph
sns.barplot(data=mean, x="attention", y="score", palette="Set2")

sns.stripplot(data=df, x="attention", y="score", palette="Set2", jitter=True, dodge=True, size=6, marker="o")

plt.title("Average Score: Focused vs Divided")
plt.ylabel("Average Score")
plt.xlabel("Attention Type")

plt.show()