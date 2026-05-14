import os
import pandas as pd 
import matplotlib.pyplot as plt 

file_path = 'Ecommerce_Data.xlsx'
if os.path.exists(file_path):
    df = pd.read_excel(file_path)
    print("File loaded Successfully!")
else:
    print(f"Error: The file '{file_path}' was not found in this folder.")

orders = pd.read_excel(file_path, sheet_name = 'Orders', engine='openpyxl')
products = pd.read_excel(file_path, sheet_name = 'Products', engine='openpyxl')
order_items = pd.read_excel(file_path, sheet_name = 'Order_Items', engine='openpyxl')
users = pd.read_excel(file_path, sheet_name = 'Users', engine='openpyxl')
 
#merging data for analysis

merged_df= pd.merge(order_items, products, on= 'product_id')
full_sales_data= pd.merge(merged_df, orders, on='order_id')
delivered_sales= full_sales_data[full_sales_data['status']== 'Delivered']

#analysis_1:  revenue by category
category_revenue= delivered_sales.groupby('category')['total_amount'].sum().sort_values(ascending = False)

#analysis_2: top 5 customers
user_sales= pd.merge(delivered_sales, users, on= 'user_id')
top_customers = user_sales.groupby('name')['total_amount'].sum().nlargest(5)

#analysis_3: monthly trends
delivered_sales['order_date']= pd.to_datetime(delivered_sales['order_date'])
monthly_sales= delivered_sales.resample('ME', on='order_date')['total_amount'].sum()

#visualization
plt.figure(figsize= (12,6))

#plot category revenue
plt.subplot(1,2,1)
category_revenue.plot(kind= 'bar', color= 'skyblue')
plt.title('Revenue by Category')
plt.ylabel('Total Sales ($)')

#plot monthly trend
plt.subplot(1,2,2)
monthly_sales.plot(kind= 'line', marker= 's', color= 'green')
plt.title('Monthly Sales Trend')
plt.ylabel('Revenue ($)')

plt.tight_layout()
plt.show()

#summary insights
print("- - - Sales Summary - - -")
print(f"Total Revenue : ${delivered_sales['total_amount'].sum():,.2f}")
print("\nTop 5 Customers :")
print(top_customers)