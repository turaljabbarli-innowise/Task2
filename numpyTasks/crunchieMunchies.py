import numpy as np

calorie_stats = np.loadtxt("../data/cereal.csv", delimiter=",")

# 2. Average calories
average_calories = calorie_stats.mean()
print(f"Competitor average: {average_calories}, ours: 60")

# 3. Sort to see distribution
calorie_stats_sorted = np.sort(calorie_stats)
print(calorie_stats_sorted)

# 4. Median
median_calories = np.median(calorie_stats)
print(f"Median: {median_calories}")

# 5. Find percentile that exceeds 60
nth_percentile = np.percentile(calorie_stats, 4)
print(f"4th percentile: {nth_percentile}")

# 6. Percentage with more than 60 calories
more_calories = (calorie_stats > 60).sum() / len(calorie_stats) * 100
print(f"{more_calories}% have more than 60 calories")

# 7. Standard deviation
calorie_std = calorie_stats.std()
print(f"Standard deviation: {calorie_std}")

# 8. Conclusion paragraph
print("Over 96% of competitors have more calories than CrunchieMunchies.")
