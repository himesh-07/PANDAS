import pandas as pd

# Load dataset
df = pd.read_csv("netflix.csv")

# Basic info
print(df.info())

# Handle missing values
df = df.dropna(subset=['country', 'release_year'])

# Movies vs TV Shows
print(df['type'].value_counts())

# Most common genres
df['listed_in'] = df['listed_in'].str.split(', ')
genres = df.explode('listed_in')
print(genres['listed_in'].value_counts().head(10))

# Year-wise content
year_data = df['release_year'].value_counts().sort_index()
print(year_data)

# Country-wise content
print(df['country'].value_counts().head(10))


