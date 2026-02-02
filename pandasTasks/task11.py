import pandas as pd

data = pd.read_csv("../data/adult.data.csv")

def age_group(age):
    if age < 35:
        return 'young'
    elif age < 70:
        return 'adult'
    else:
        return 'retiree'

data['AgeGroup'] = data['age'].apply(age_group)
print(data[['age', 'AgeGroup']].head(10))
