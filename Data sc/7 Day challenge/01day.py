import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

data = pd.read_csv('olist_customers_dataset.csv')
print(data.head())

print(data.info())

# state = data["customer_state"]
# print(state)
# print(data["customer_city"])

# Filter dataset by city being sao paulo
sao_paulo = data[data['customer_city'] == 'sao paulo']
# print("Sao Paulo", sao_paulo['customer_id'].count())

# Sort the dataset
sorted_dataset = data.sort_values("customer_zip_code_prefix")
# print(sorted_dataset.head())


# Grouping the dataset
# counting how many customers in each city
state_count = data.groupby('customer_city')['customer_id'].count()
# print(state_count)

# Handle missing values
data = data.dropna()
print(data)

# VISULISATION : number of customers by zip code in sao paulo
zip_counts = sao_paulo['customer_zip_code_prefix'].value_counts().reset_index()
zip_counts.columns = ['zip_code', 'customer_count']

plt.figure(figsize=(12, 6))
sns.barplot(data = zip_counts, x='zip_code', y = 'customer_count', palette='viridis')
plt.show()

