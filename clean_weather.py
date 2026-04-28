import pandas as pd

df = pd.read_csv('weatherHistory.csv')
print("Shape:", df.shape)
print(df.isnull().sum())
print("Duplicates:", df.duplicated().sum())
df = df.drop_duplicates()
print("After dedup:", df.shape)
df['Precip Type'] = df['Precip Type'].fillna('unknown')
df = df.drop(columns=['Loud Cover'])
df['Formatted Date'] = pd.to_datetime(
    df['Formatted Date'], utc=True
)
df['Pressure (millibars)'] = df['Pressure (millibars)'].replace(0.0, pd.NA)
df['Pressure (millibars)'] = df['Pressure (millibars)'].fillna(
    df['Pressure (millibars)'].median()
)
df.to_csv('weatherHistory_cleaned.csv', index=False)
print("Done! Final shape:", df.shape)