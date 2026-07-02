import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score
import matplotlib.pyplot as plt

df = pd.read_csv("data/eco2mix-regional-cons-def.csv", delimiter=';', low_memory=False)

df['Consommation (MW)'] = df['Consommation (MW)'].fillna(0)
df['Thermique (MW)'] = df['Thermique (MW)'].fillna(0)
df['Nucléaire (MW)'] = df['Nucléaire (MW)'].fillna(0)
df['Eolien (MW)'] = pd.to_numeric(df['Eolien (MW)'], errors='coerce').fillna(0)
df['Solaire (MW)'] = df['Solaire (MW)'].fillna(0)
df['Hydraulique (MW)'] = df['Hydraulique (MW)'].fillna(0)
df['Pompage (MW)'] = df['Pompage (MW)'].fillna(0)
df['Bioénergies (MW)'] = df['Bioénergies (MW)'].fillna(0)

colonnes_tco = ["TCO Thermique (%)", "TCO Nucléaire (%)", "TCO Eolien (%)",
                "TCO Hydraulique (%)", "TCO Solaire (%)", "TCO Bioénergies (%)"]
df[colonnes_tco] = df[colonnes_tco].fillna(0)
df = df[(df[colonnes_tco] != 0).any(axis=1)]

X = df[['Thermique (MW)', 'Nucléaire (MW)', 'Eolien (MW)', 'Solaire (MW)', 'Hydraulique (MW)',
        'Pompage (MW)', 'Bioénergies (MW)'] + colonnes_tco]
y = df['Consommation (MW)']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

model = LinearRegression()
model.fit(X_train, y_train)
y_pred = model.predict(X_test)

rmse = mean_squared_error(y_test, y_pred, squared=False)
r2 = r2_score(y_test, y_pred)
print(f'RMSE: {rmse}')
print(f'R²: {r2}')

plt.figure(figsize=(10, 6))
plt.scatter(y_test, y_pred, color='blue')
plt.plot([y_test.min(), y_test.max()], [y_test.min(), y_test.max()], color='red', linewidth=2)
plt.xlabel('Vraies valeurs')
plt.ylabel('Prédictions')
plt.title('Prédictions vs Réalité')
plt.show()
