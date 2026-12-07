import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# 1. Create Sample Sales Data
np.random.seed(42)
data = {
    'Order_ID': range(1001, 1101),
    'Date': pd.date_range(start='2026-01-01', periods=100, freq='D'),
    'Category': np.random.choice(['Electronics', 'Furniture', 'Office Supplies'], 100),
    'Region': np.random.choice(['North', 'South', 'East', 'West'], 100),
    'Sales': np.random.uniform(50, 1200, 100).round(2),
    'Profit': np.random.uniform(-50, 350, 100).round(2)
}
df = pd.DataFrame(data)
df.loc[5:8, 'Sales'] = np.nan

# 2. Clean Data & Add Metrics
df['Sales'] = df['Sales'].fillna(df['Sales'].median())
df['Profit_Margin_%'] = ((df['Profit'] / df['Sales']) * 100).round(2)

# 3. Print Summary Table
summary = df.groupby('Category')[['Sales', 'Profit']].sum().sort_values(by='Sales', ascending=False)
print("\n=== CATEGORY SALES & PROFIT SUMMARY ===")
print(summary)

# 4. Save & Display Chart
summary['Sales'].plot(kind='bar', color=['#2b5c8f', '#4a90e2', '#7fb3d5'], title='Total Sales by Category')
plt.ylabel('Revenue ($)')
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig('sales_chart.png')
print("\nChart saved as 'sales_chart.png'!")
plt.show()