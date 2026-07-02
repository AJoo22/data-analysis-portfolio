import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("E-commerce.csv", index_col=1)
df.info()
print(df["Annual Income"].head())

sorted_income = sorted(df["Annual Income"])
x_values = range(len(sorted_income))

plt.scatter(x_values, sorted_income)
plt.xlabel("Index (sorted)")
plt.ylabel("Annual Income")
plt.title("Scatter Plot of Annual Income (Sorted)")
plt.show()
