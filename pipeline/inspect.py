# FIRST

# import pandas as pd

# file_path = "data/raw/adult.csv"

# df = pd.read_csv(file_path, header=None)

# print("First 5 records:")
# print(df.head())

# print("\nDataset shape:")
# print(df.shape)

# print("\nColumn information:")
# print(df.info())

# print("\nMissing values:")
# print(df.isnull().sum())

# SECOND 

import pandas as pd

file_path = "data/raw/adult.csv"

columns = [
    "age",
    "workclass",
    "fnlwgt",
    "education",
    "education_num",
    "marital_status",
    "occupation",
    "relationship",
    "race",
    "sex",
    "capital_gain",
    "capital_loss",
    "hours_per_week",
    "native_country",
    "income"
]

df = pd.read_csv(
    file_path,
    header=None,
    names=columns,
    skipinitialspace=True
)

print("Column names:")
print(df.columns.tolist())

print("\nFirst 5 records:")
print(df.head())

print("\nData types:")
print(df.dtypes)

print("\nMissing values represented by ?:")
print((df == "?").sum())