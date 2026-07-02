import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/eco2mix-regional-cons-def.csv", sep=";", low_memory=False)

cols_to_fill = ['Thermique (MW)', 'Nucléaire (MW)', 'Solaire (MW)', 'Hydraulique (MW)', 'Pompage (MW)', 'Bioénergies (MW)']
for col in cols_to_fill:
    df[col] = df[col].fillna(0)
df['Eolien (MW)'] = pd.to_numeric(df['Eolien (MW)'], errors='coerce').fillna(0)
df['Consommation (MW)'] = df['Consommation (MW)'].fillna(0)

df['Production (MW)'] = df[cols_to_fill + ['Eolien (MW)']].sum(axis=1)
df['Date'] = pd.to_datetime(df['Date'])

plt.figure(figsize=(14, 7))
plt.hist(df['Production (MW)'], bins=10, alpha=0.5, label='Production (MW)', color='blue')
plt.hist(df['Consommation (MW)'], bins=10, alpha=0.5, label='Consommation (MW)', color='green')
plt.title("Distribution de la production et consommation d'électricité")
plt.xlabel('Puissance (MW)')
plt.ylabel('Fréquence')
plt.legend()
plt.grid()
plt.show()
