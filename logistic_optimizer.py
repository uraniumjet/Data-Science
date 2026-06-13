import pandas as pd
import numpy as np

# 1. Load our enterprise sales matrix
df = pd.read_csv('ecommerce_sales.csv')

# 2. Vectorized Math: Calculate the exact absolute profit for every single order
df['profit'] = df['retail_price'] - df['wholesale_cost']

# 3. Calculate Profit Margin Percentage (Critical Business Metric)
df['profit_margin_pct'] = (df['profit'] / df['retail_price']) * 100

supply_chain_issues = df[(df['delivery_status'] == 'Delayed') | (df['profit_margin_pct'] < 25.0)]

# Grouping by Category AND Hub simultaneously to find the top performer
hub_analysis = df.groupby(['product_category', 'shipping_hub']).agg({
    'profit': 'sum',
    'profit_margin_pct': 'mean'
}).sort_values(by='profit', ascending=False)

# Separate tracking dataset containing flat-rate freight adjustments
shipping_matrix = {
    'order_id': range(5001, 5251), # Matches your 250 orders exactly
    'carrier_service': np.random.choice(['FedEx', 'DHL', 'BlueDart'], size=250, p=[0.4, 0.3, 0.3]),
    'freight_cost': np.random.randint(80, 350, size=250) # Extra cost per package
}
df_shipping_costs = pd.DataFrame(shipping_matrix)

#merged the shiping cost dataframe with df to find the total profit 

df_merged = pd.merge(df, df_shipping_costs, on = 'order_id')

df_merged['net_profit_after_shipping'] = df_merged['profit'] - df_merged['freight_cost']


# 1. Inject month data for the timeline analysis
np.random.seed(42)
df_merged['order_month'] = np.random.choice(['January', 'February', 'March'], size=len(df_merged))

# 2. Reshape the data to show total monthly gross revenue
revenue_grid = df_merged.pivot_table(
    values='retail_price', 
    index='product_category', 
    columns='order_month', 
    aggfunc='sum'
)

print("\n--- Final Executive Strategic Revenue Grid ---")
print(revenue_grid)