import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/eco2mix-regional-cons-def.csv", sep=";", low_memory=False)

cols_to_fill = ['Thermique (MW)', 'Nucléaire (MW)', 'Solaire (MW)', 'Hydraulique (MW)', 'Pompage (MW)', 'Bioénergies (MW)']
for col in cols_to_fill:
    df[col] = df[col].fillna(0)
df['Eolien (MW)'] = pd.to_numeric(df['Eolien (MW)'], errors='coerce').fillna(0)
cols_to_fill.append('Eolien (MW)')

production_by_region = df.groupby('Région')[cols_to_fill].sum()
production_by_region['Production Totale'] = production_by_region.sum(axis=1)
sorted_production_by_region = production_by_region.sort_values(by='Production Totale', ascending=False)

plot_data = sorted_production_by_region.drop(columns=['Production Totale'])
plt.figure(figsize=(14, 7))
plot_data.plot(kind='bar', stacked=True)
plt.title("Répartition de la production d'électricité par source d'énergie et par région")
plt.xlabel('Région')
plt.ylabel('Production (MW)')
plt.legend(title="Source d'énergie")
plt.grid(axis='y')
plt.tight_layout()

mix_energetique = production_by_region[cols_to_fill].sum().sort_values(ascending=False)
print("Mix énergétique (production totale par source d'énergie) :")
for source, production in mix_energetique.items():
    print(f"{source:<25}: {production:,.0f} MW")

print(f"\nMoyenne de la production : {mix_energetique.mean():,.0f} MW")
print(f"Médiane de la production : {mix_energetique.median():,.0f} MW")

source_dominante = mix_energetique.idxmax()
print(f"\nSource d'énergie dominante : {source_dominante} avec {mix_energetique.max():,.0f} MW")

renouvelables_par_region = (
    production_by_region['Eolien (MW)']
    + production_by_region['Solaire (MW)']
    + production_by_region['Hydraulique (MW)']
    + production_by_region['Bioénergies (MW)']
)
print("\nProduction des énergies renouvelables par région :")
print(renouvelables_par_region.sort_values(ascending=False))

plt.show()
