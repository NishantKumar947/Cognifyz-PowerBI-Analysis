import pandas as pd

# 1. Dataset ko load karein
df = pd.read_csv("../Data/Dataset  cognifyz.csv")

print("============ LEVEL 2 - TASK 1: RESTAURANT RATINGS ============")

# 2. Rating ranges banane ke liye bins ka istemal karenge
# Bins: -1 se 0 (0 rating), 0 se 2, 2 se 3, 3 se 4, 4 se 5
bins = [-1, 0, 2, 3, 4, 5]
labels = ['0.0 Rating', '0.1 - 2.0', '2.1 - 3.0', '3.1 - 4.0', '4.1 - 5.0']
df['Rating Range'] = pd.cut(df['Aggregate rating'], bins=bins, labels=labels)

# Rating range ka count nikaalna
rating_distribution = df['Rating Range'].value_counts().sort_index()

print("1. Rating Distribution & Most Common Range:")
for r_range, count in rating_distribution.items():
    print(f"   - {r_range:<12}: {count} restaurants")

most_common_range = rating_distribution.idxmax()
print(f"\n   * Most Common Rating Range is: '{most_common_range}'")

# 3. Average votes calculate karna
average_votes = df['Votes'].mean()
print(f"\n2. Average number of votes received by restaurants: {average_votes:.2f} votes")
print("==============================================================")