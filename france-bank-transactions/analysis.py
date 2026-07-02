import pandas as pd

df_finance = pd.read_csv('filtered_data_fixed.csv', sep=';', encoding='utf-8')
df_finance.columns = df_finance.columns.str.replace('\n', '', regex=True)

df_finance['Date opé.'] = df_finance['Date opé.'].replace('nan', pd.NaT)
df_finance['Date opé.'] = pd.to_datetime(df_finance['Date opé.'].astype(str) + '.2024', format='%d.%m.%Y', errors='coerce')
df_finance['Date valeur'] = pd.to_datetime(df_finance['Date valeur'].astype(str) + '.2024', format='%d.%m.%Y', errors='coerce')

df_finance['Débit'] = df_finance['Débit'].astype(str).replace({',': '.', ' ': ''}, regex=True).astype(float)
df_finance['Crédit'] = df_finance['Crédit'].astype(str).replace({',': '.', ' ': ''}, regex=True).astype(float)

total_debit = df_finance['Débit'].sum()
total_credit = df_finance['Crédit'].sum()

print(f"Total Debit: {total_debit}")
print(f"Total Credit: {total_credit}")
print(df_finance.head())
