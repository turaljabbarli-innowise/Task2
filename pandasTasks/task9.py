import pandas as pd

data = pd.read_csv("../data/adult.data.csv")

max_hours = data['hours-per-week'].max()
print("Max hours:", max_hours)

max_workers = data[data['hours-per-week'] == max_hours]
print("People working max hours:", len(max_workers))

rich_percent = (max_workers['salary'] == '>50K').mean() * 100
print("Percent earning >50K:", rich_percent)
