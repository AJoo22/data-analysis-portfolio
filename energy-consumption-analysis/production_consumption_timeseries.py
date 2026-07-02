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

plt.figure(figsize=(12, 7))
plt.plot(df['Date'], df['Production (MW)'], label='Production (MW)', color='blue', linewidth=2)
plt.plot(df['Date'], df['Consommation (MW)'], label='Consommation (MW)', color='green', linewidth=2)
plt.title("Production et consommation d'électricité au fil du temps")
plt.xlabel('Date')
plt.ylabel('Power (MW)')
plt.legend()
plt.grid()
plt.show()
