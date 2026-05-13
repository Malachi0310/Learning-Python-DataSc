import seaborn as sns
import matplotlib.pyplot as plt
df = sns.load_dataset("tips")

# print(df.info())
# print(df.head())

df = df.dropna()
# print(df['total_bill'])

# print(df[df["sex"] == "Female"])

# df = df.sort_values("tip", ascending=False)
# print(df)

# # Who tips more male or female
# tip = df.groupby('sex')['tip'].sum()
# print(tip)

# # Who's bill is higher male or female
# # Also conclude that male order more 
# bill = df.groupby("sex")["total_bill"].sum()
# print(bill)

# sns.stripplot(data=df)
# plt.show()



# --- INVESTIGATION ---
# Find out how many people tip 10% of their bill

# print(df["tip"][0])


# Set a counter to check how many are 10 percent of tip
percent_10 = 0

# Set a counter to check total of entries
total_entries = 0

# More than 10 percent
percent_more_10 = 0
# Less than 10 percent
percent_less_10 = 0
# Loop through dataset
for i in range(len(df["tip"])):

    # Calculate the percentage
    percent = df["tip"][i]/df["total_bill"][i] * 100/1

    # Check if percentage is actually 10 percent
    if int(percent) == 10:
        percent_10 += 1
        total_entries +=1
    elif int(percent) > 10:
        percent_more_10 +=1
        total_entries +=1
    elif int(percent) < 10:
        percent_less_10 +=1
        total_entries +=1
    else:
        total_entries +=1

print(f"How many people tip 10% of their bill? {percent_10}")
print(f"How many people tip more than 10%? {percent_more_10}")
print(f"How many people tip less than 10%? {percent_less_10}")
print(f"Out of how many people? {total_entries}")


