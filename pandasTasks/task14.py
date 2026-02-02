import pandas as pd

data = pd.read_csv("../data/adult.data.csv")

grouped = data.groupby('occupation')

def filter_func(group):
    avg_age = group['age'].mean() <= 40
    min_hours = (group['hours-per-week'] > 5).all()
    return avg_age and min_hours

filtered = grouped.filter(filter_func)
print(filtered['occupation'].value_counts())
