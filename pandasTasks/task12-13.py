import pandas as pd

data = pd.read_csv("../data/adult.data.csv")

high_earners = data[data['salary'] == '>50K']

counts = high_earners.groupby('AgeGroup').size()
print(counts)

print("Group with most >50K:", counts.idxmax())
