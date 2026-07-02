import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/eco2mix-regional-cons-def.csv", sep=";", low_memory=False)
df['Consommation (MW)'] = df['Consommation (MW)'].fillna(0)

consumption_by_region = df.groupby('Région')['Consommation (MW)'].sum().sort_values(ascending=False)

fig, (ax_bar, ax_pie) = plt.subplots(1, 2, figsize=(16, 7))

consumption_by_region.plot(kind='bar', color='orange', ax=ax_bar)
ax_bar.set_title("Consommation d'électricité par région")
ax_bar.set_xlabel('Région')
ax_bar.set_ylabel('Consommation (MW)')
ax_bar.grid(axis='y')

ax_pie.pie(consumption_by_region, labels=consumption_by_region.index, autopct='%1.1f%%')
ax_pie.set_title("Répartition de la consommation d'électricité par région")
ax_pie.axis('equal')

plt.tight_layout()
plt.show()
