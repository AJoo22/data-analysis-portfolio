import pandas as pd

# Load the data
df = pd.read_csv("FInance.csv", sep=";")

# Drop unnecessary columns
df = df.drop(columns=["Unnamed: 6", "Unnamed: 7"])

# Function to assign the correct year
def add_year_to_date(date_str):
    if isinstance(date_str, str):
        if "Dec" in date_str:  # If the date contains "Dec"
            return f"{date_str} 2023"
        else:
            return f"{date_str} 2024"
    return date_str

# Add the year to dates
df['Date'] = df['Date'].apply(add_year_to_date)

# Convert 'Date' to datetime
df['Date'] = pd.to_datetime(df['Date'], format="%d-%b %Y", errors="raise")

# Clean 'Débit' and 'Crédit' columns (remove commas and spaces)
df['Débit'] = df['Débit'].str.replace(",", "").str.replace(" ", "").astype(float)
df['Crédit'] = df['Crédit'].str.replace(",", "").str.replace(" ", "").astype(float)

# Display DataFrame information
print(df.info())

# Preview the first rows
print(df.head())
