import pandas as pd

data = pd.read_csv("../data/adult.data.csv")

men = data[data['sex'] == 'Male']

married_men = men[men['marital-status'].str.startswith('Married')]
unmarried_men = men[~men['marital-status'].str.startswith('Married')]

married_rich = (married_men['salary'] == '>50K').mean()
unmarried_rich = (unmarried_men['salary'] == '>50K').mean()

print("Married men >50K:", married_rich)
print("Unmarried men >50K:", unmarried_rich)
