import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Loading a dataset
df = pd.read_csv('olist_order_payments_dataset.csv')

# #  Displaying first five rows
# print(df.head())
# # print(df['order_id'])

# # filtering payment value rows to show only values greater than 100
# filtered_payments = df[df['payment_value'] > 100]

# # Sorting values according to payment value in descending order
# df = df.sort_values('payment_value', ascending=False)
# # print(df)

# print(df.head())

# # grouping data and perfomring statistical calculations
# df = df.groupby("payment_type")['payment_value'].mean()
# # print(df)

# # Handle missing data
# df = df.dropna()
# print(df)

# --- VISULISATION --- 

sns.violinplot(data = df, x='payment_value', y='payment_type')
plt.title('Distribution of Payment Values by Payment Type')
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

