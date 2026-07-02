import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("E-commerce.csv", index_col=1)

income_by_gender = df.groupby('Gender')['Annual Income'].sum()
print(income_by_gender)

plt.barh(income_by_gender.index, income_by_gender.values)
plt.xlabel("Total Annual Income")
plt.ylabel("Gender")
plt.title("Total Annual Income by Gender")
plt.show()
