import pandas as pd

# 1. Dataset ko load karein
df = pd.read_csv("../Data/Dataset  cognifyz.csv")

print("============ LEVEL 1 - TASK 4: ONLINE DELIVERY ============")

# 2. Online delivery offer karne wale restaurants ka percentage nikaalna
online_delivery_counts = df['Has Online delivery'].value_counts()
total_restaurants = len(df)
pct_online_delivery = (online_delivery_counts.get('Yes', 0) / total_restaurants) * 100

print(f"1. Percentage of restaurants offering Online Delivery: {pct_online_delivery:.2f}%")
print(f"   - Online Delivery Available ('Yes'): {online_delivery_counts.get('Yes', 0)} restaurants")
print(f"   - Online Delivery Not Available ('No'): {online_delivery_counts.get('No', 0)} restaurants")

# 3. Average ratings ka comparison karna
avg_rating_delivery = df.groupby('Has Online delivery')['Aggregate rating'].mean()

print("\n2. Comparison of Average Ratings:")
print(f"   - Average Rating WITHOUT Online Delivery ('No') : {avg_rating_delivery.get('No', 0):.2f}")
print(f"   - Average Rating WITH Online Delivery ('Yes')   : {avg_rating_delivery.get('Yes', 0):.2f}")
print("===========================================================")