import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


read_df=pd.read_csv("market1.csv")
print(read_df.head())
print("\n")
sum_sale=read_df.groupby('TransactionID')['Price'].sum().reset_index()
print(sum_sale)
print("\n")
top_sale=read_df['Product '].value_counts().reset_index()
print(top_sale.head(3))
print("\n")
date_sale=read_df.groupby('Date')['Price'].sum().reset_index()
print(date_sale)

plt.Figure(figsize=(11,6))
sns.barplot(data=sum_sale,x='TransactionID',y='Price',palette='Blues')
plt.title('total sale per custumer')
plt.show()