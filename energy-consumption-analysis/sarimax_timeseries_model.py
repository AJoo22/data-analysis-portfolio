import pandas as pd
import matplotlib.pyplot as plt
from statsmodels.tsa.statespace.sarimax import SARIMAX
from statsmodels.tsa.stattools import adfuller
from sklearn.metrics import mean_squared_error, r2_score

df = pd.read_csv("data/eco2mix-regional-cons-def.csv", delimiter=';', low_memory=False)
df['Consommation (MW)'] = df['Consommation (MW)'].fillna(0)

df['Date'] = pd.to_datetime(df['Date'])
df.set_index('Date', inplace=True)

region = 'Île-de-France'
df = df[df['Région'] == region]

result = adfuller(df['Consommation (MW)'])
print('Test de Dickey-Fuller:')
print(f'Statistic: {result[0]}')
print(f'p-value: {result[1]}')
print("Stationnaire." if result[1] <= 0.05 else "Non stationnaire, différenciation nécessaire.")

df = df[~df.index.duplicated(keep='first')]
df['diff'] = df['Consommation (MW)'].diff().dropna()

model = SARIMAX(df['Consommation (MW)'],
                order=(1, 1, 1),
                seasonal_order=(1, 1, 1, 12),
                enforce_stationarity=False,
                enforce_invertibility=False)
results = model.fit()
print(results.summary())

df['prediction'] = results.predict(start=df.index.min(), end=df.index.max())

forecast_period = 36
forecast = results.get_forecast(steps=forecast_period)
forecast_index = pd.date_range(start=df.index[-1], periods=forecast_period + 1, freq='M')[1:]
df_forecast = pd.DataFrame(forecast.predicted_mean, index=forecast_index, columns=['forecast'])

df_zoom = df['2020-01-01':'2024-12-31']
df_forecast_zoom = df_forecast['2020-01-01':'2024-12-31']

rmse = mean_squared_error(df['Consommation (MW)'], df['prediction'], squared=False)
r2 = r2_score(df['Consommation (MW)'], df['prediction'])
print(f"RMSE des prédictions historiques : {rmse}")
print(f"R² des prédictions historiques : {r2}")

plt.figure(figsize=(12, 6))
plt.plot(df_zoom.index, df_zoom['Consommation (MW)'], label='Valeurs réelles')
plt.plot(df_zoom.index, df_zoom['prediction'], label='Prédictions historiques', color='orange')
plt.plot(df_forecast_zoom.index, df_forecast_zoom['forecast'], label='Prévisions futures', color='green', linestyle='dashed')
plt.xlabel('Date')
plt.ylabel('Consommation (MW)')
plt.title(f"Prédiction de la consommation d'énergie - Région : {region}")
plt.legend()
plt.grid(True)
plt.show()
