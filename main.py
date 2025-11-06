import pandas as pd
import matplotlib.pyplot as plt
import sqlite3

# Load dataset
df = pd.read_csv("sales.csv",encoding='latin1')

# Clean and analyze data
print(df.head())
print(df.describe())

# Top 5 states by sales
top_states = df.groupby('State')['Sales'].sum().sort_values(ascending=False).head(5)
print("Top 5 states by sales:\n", top_states)

# Save to SQL database
conn = sqlite3.connect('sales_data.db')
df.to_sql('sales', conn, if_exists='replace', index=False)
print("Data saved to sales_data.db")

# Plot
top_states.plot(kind='bar', title='Top 5 States by Sales')
plt.show()