import pandas as pd

data = pd.read_csv("../data/adult.data.csv")

print(data['sex'].value_counts())
