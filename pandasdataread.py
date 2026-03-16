import pandas as pd

data={'Name':['kamali','Gowri','lakshmi'],
      'age':[20,22,25],
      'City':['Vijayawada','Vijayawada','Hyderabad']}

# Create a DataFrame
df = pd.DataFrame(data)

# Display first 5 rows
print(df.head())

# 1. Saving to CSV
# index=False avoids adding the row numbers as a separate column
df.to_csv('output_data.csv', index=False, encoding='utf-8')

# read the csv file
df=pd.read_csv('output_data.csv')

#sep is a parameter used as delimiter, default is ,
df=pd.read_csv('output_data.csv', sep='@')
print(df)