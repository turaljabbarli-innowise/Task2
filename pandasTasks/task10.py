import pandas as pd

data = pd.read_csv("../data/adult.data.csv")

result = data.groupby(['native-country', 'salary'])['hours-per-week'].mean()
print(result)
