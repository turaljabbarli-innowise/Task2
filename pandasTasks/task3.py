import pandas as pd

data = pd.read_csv("../data/adult.data.csv")

us_count = (data['native-country'] == 'United-States').sum()
total = len(data)
print(us_count / total)
