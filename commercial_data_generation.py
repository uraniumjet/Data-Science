import pandas as pd
import numpy as np

np.random.seed(101)

# Base transactional profiles
categories = ['Electronics', 'Jewelry', 'Printing Supplies', 'Home Appliances']
hubs = ['Delhi Hub', 'Mumbai Hub', 'Bangalore Hub']
status = ['Delivered', 'Delayed', 'In Transit']

eco_data = {
    'order_id': range(5001, 5251), # 250 orders
    'product_category': np.random.choice(categories, size=250, p=[0.3, 0.25, 0.2, 0.25]),
    'wholesale_cost': np.random.randint(500, 4500, size=250), # Cost to buy item
    'retail_price': np.random.randint(600, 6000, size=250),   # Selling price
    'shipping_hub': np.random.choice(hubs, size=250),
    'delivery_status': np.random.choice(status, size=250, p=[0.7, 0.15, 0.15]),
    'days_in_transit': np.random.randint(1, 14, size=250)
}

# Ensure retail price is always higher than cost so we don't accidentally simulate losing money everywhere
df_eco = pd.DataFrame(eco_data)
df_eco['retail_price'] = df_eco[['wholesale_cost', 'retail_price']].max(axis=1) + np.random.randint(50, 500)

df_eco.to_csv('ecommerce_sales.csv', index=False)
print("Project 2 data generated! 'ecommerce_sales.csv' is ready in your folder.")