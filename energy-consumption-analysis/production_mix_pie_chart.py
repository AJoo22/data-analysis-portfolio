import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/eco2mix-regional-cons-def.csv", sep=";", low_memory=False)

for col in ['Thermique (MW)', 'Nucléaire (MW)', 'Solaire (MW)', 'Hydraulique (MW)', 'Pompage (MW)', 'Bioénergies (MW)']:
    df[col] = df[col].fillna(0)
df['Eolien (MW)'] = pd.to_numeric(df['Eolien (MW)'], errors='coerce').fillna(0)

production_par_type = {
    'Thermique': df['Thermique (MW)'].sum(),
    'Nucléaire': df['Nucléaire (MW)'].sum(),
    'Eolien': df['Eolien (MW)'].sum(),
    'Solaire': df['Solaire (MW)'].sum(),
    'Hydraulique': df['Hydraulique (MW)'].sum(),
    'Pompage': df['Pompage (MW)'].sum(),
    'Bioénergies': df['Bioénergies (MW)'].sum(),
}

plt.figure(figsize=(10, 8))
plt.pie(production_par_type.values(), labels=production_par_type.keys(), autopct='%1.1f%%', startangle=140, colors=plt.cm.tab20.colors)
plt.title("Répartition de la production d'énergie par type")
plt.axis('equal')
plt.tight_layout()
plt.show()
