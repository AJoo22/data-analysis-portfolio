import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load the CSV file
filename = "luxembourg_properties.csv"
data = pd.read_csv(filename)

# Preprocessing for 'Price' column
# Remove non-numeric characters and handle invalid values
data['Price'] = data['Price'].str.replace('€', '', regex=False)  # Remove the Euro symbol
data['Price'] = data['Price'].str.replace(',', '', regex=False)  # Remove commas
data['Price'] = data['Price'].str.replace(r'\u202f', '', regex=True)  # Remove narrow no-break space
data['Price'] = data['Price'].str.replace(r'\D', '', regex=True)  # Remove any non-numeric characters
data['Price'] = data['Price'].str.strip()  # Remove leading/trailing spaces

# Convert 'Price' to numeric, invalid values will become NaN
data['Price'] = pd.to_numeric(data['Price'], errors='coerce')

# Preprocessing for 'Surface' column
# Extract numeric part of 'Surface' in case of ranges like 'De 19 à 268'
data['Surface'] = data['Surface'].str.extract('(\d+)', expand=False)  # Extract first number
data['Surface'] = pd.to_numeric(data['Surface'], errors='coerce')  # Convert to numeric

# Drop rows with missing or invalid data
data.dropna(subset=['Price', 'Surface'], inplace=True)

# 1. Price Distribution
plt.figure(figsize=(10, 6))
sns.histplot(data['Price'], bins=20, kde=True, color='skyblue')
plt.title('Distribution of Property Prices')
plt.xlabel('Price (€)')
plt.ylabel('Frequency')
plt.grid(True)
plt.show()

# 2. Surface Area Analysis
plt.figure(figsize=(10, 6))
sns.histplot(data['Surface'], bins=20, kde=True, color='lightgreen')
plt.title('Distribution of Property Surface Areas')
plt.xlabel('Surface Area (m²)')
plt.ylabel('Frequency')
plt.grid(True)
plt.show()

# 3. Properties by Location
plt.figure(figsize=(12, 6))
location_counts = data['Location'].value_counts()
sns.barplot(x=location_counts.index, y=location_counts.values, palette='viridis')
plt.title('Number of Properties by Location')
plt.xlabel('Location')
plt.ylabel('Number of Properties')
plt.xticks(rotation=45)
plt.grid(axis='y')
plt.show()
