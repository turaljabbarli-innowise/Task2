import pandas as pd

data = pd.read_csv("../data/adult.data.csv")

high_earners = data[data['salary'] == '>50K']['age']
low_earners = data[data['salary'] == '<=50K']['age']

print("High earners - Mean:", high_earners.mean(), "Std:", high_earners.std())
print("Low earners - Mean:", low_earners.mean(), "Std:", low_earners.std())
