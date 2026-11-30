# Reflections
# 1 - A boolean filter asks a yes-or-no question about each row and keeps the rows where the answer is yes.
# 2 - df["revenue"] gives me a Series, or a single column of values. df[["revenue"]] gives me a DataFrame, or a table with one column. The distinction matters when my next step expects a table, even if I only need the revenue column.
# 3 - I’d choose pandas because I can run the same script on next month’s sales file and repeat every filter and calculation without redoing the steps by hand.

# Exercise 1
import pandas as pd

df = pd.read_csv('data/retail_sales.csv')

print(df.head())
print(df.shape)
print(df.columns.tolist())
print(df.dtypes)

# Exercise 2
south = df[df['region'] == 'South']

print(len(south))
print(south.head())

# Exercise 3
top_five = df.sort_values('revenue', ascending=False).head(5)
print(top_five)

# Exercise 4
big_south = df[(df['region'] == 'South') & (df['revenue'] > 1000)]

print(len(big_south))
print(big_south.head())

# Exercise 5 
df['per_unit'] = df['revenue'] / df['quantity']

print(df.head())
print(df['per_unit'].mean())

# Exercise 6
print(df['region'].unique())
print(df['region'].value_counts())

# Exercise 7 
selected_columns = df[['region', 'product', 'revenue']]

print(selected_columns.shape)

# exercise 8 
df.to_csv('data/explored.csv', index=False)