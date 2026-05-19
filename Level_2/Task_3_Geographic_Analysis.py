import pandas as pd
import matplotlib.pyplot as plt

# 1. Dataset ko load karein
df = pd.read_csv("../Data/Dataset  cognifyz.csv")

print("============ LEVEL 2 - TASK 3: GEOGRAPHIC ANALYSIS ============")

# 2. Galat coordinates (0,0) ko filter out karna taaki analysis sahi ho
df_valid_geo = df[(df['Longitude'] != 0) & (df['Latitude'] != 0)]

print(f"Total restaurants in dataset: {len(df)}")
print(f"Restaurants with valid coordinates for mapping: {len(df_valid_geo)}")

# 3. Sabse bade clusters ka pata lagana (Top cities alphabetically/concentration wise)
top_cities_geo = df_valid_geo['City'].value_counts().head(3)
print("\n1. Key Insights on Clusters:")
print("   - India ke Delhi-NCR region mein sabse bada cluster hai:")
for city, count in top_cities_geo.items():
    print(f"     * {city:<12}: {count} restaurants")

# 4. Scatter Plot banana Longitude aur Latitude ka use karke
# Guideline ke mutabiq .figure() use nahi karenge aur savefig use karenge
plt.scatter(df_valid_geo['Longitude'], df_valid_geo['Latitude'], 
            alpha=0.5, c='#FF5722', edgecolors='black', s=15)

plt.xlabel('Longitude')
plt.ylabel('Latitude')
plt.title('Geographic Distribution and Clusters of Restaurants')
plt.grid(True, linestyle='--', alpha=0.5)

# Plot ko save karna
plt.savefig("restaurant_geographic_clusters.png", bbox_inches='tight')

print("\n2. Scatter plot successfully created and saved as 'restaurant_geographic_clusters.png'!")
print("===============================================================")