import pandas as pd
import matplotlib.pyplot as plt

# 1. Dataset ko load karein
df = pd.read_csv("../Data/Dataset  cognifyz.csv")

print("============ LEVEL 1 - TASK 3: PRICE RANGE DISTRIBUTION ============")

# 2. Price range ke hisab se restaurants ka count nikaalna
price_counts = df['Price range'].value_counts().sort_index()
total_restaurants = len(df)

# 3. Har price range ka percentage calculate karke print karna
print("1. Percentage of restaurants in each price range category:")
for price_range, count in price_counts.items():
    percentage = (count / total_restaurants) * 100
    print(f"   - Price Range {price_range}: Count = {count:<5} | Percentage = {percentage:.2f}%")

# 4. Chart banana (Distribution visualize karne ke liye)
# Matplotlib ki guidelines ke mutabiq `.figure()` use nahi karenge
colors = ['#4AAF11', '#2196F3', '#FF9800', '#F44336'] # Alag-alag ranges ke liye colors
plt.bar(price_counts.index.astype(str), price_counts.values, color=colors, edgecolor='black')

plt.xlabel('Price Range Category')
plt.ylabel('Number of Restaurants')
plt.title('Distribution of Price Ranges Among Restaurants')
plt.grid(axis='y', linestyle='--', alpha=0.7)

# Chart ko image file ke roop mein save karna
plt.savefig("price_range_distribution.png", bbox_inches='tight')
print("\n2. Chart successfully created and saved as 'price_range_distribution.png'!")
print("====================================================================")