import pandas as pd

data = pd.read_csv("../data/adult.data.csv")

stats = data.groupby(['race', 'sex'])['age'].describe()
print(stats)

print(stats.loc[('Asian-Pac-Islander', 'Male'), 'max'])
