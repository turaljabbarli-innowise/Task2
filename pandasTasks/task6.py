import pandas as pd

data = pd.read_csv("../data/adult.data.csv")

high_earners = data[data['salary'] == '>50K']
higher_ed = ['Bachelors', 'Prof-school', 'Assoc-acdm', 'Assoc-voc', 'Masters', 'Doctorate']

all_educated = high_earners['education'].isin(higher_ed).all()
print(all_educated)
