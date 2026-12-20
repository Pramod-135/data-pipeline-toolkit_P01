# FIRST

# import pandas as pd

# file_path = "data/raw/adult.csv"

# columns = [
#     "age", "workclass", "fnlwgt", "education",
#     "education_num", "marital_status", "occupation",
#     "relationship", "race", "sex", "capital_gain",
#     "capital_loss", "hours_per_week", "native_country",
#     "income"
# ]

# df = pd.read_csv(
#     file_path,
#     header=None,
#     names=columns,
#     skipinitialspace=True
# )

# # Convert ? into missing values
# df.replace("?", pd.NA, inplace=True)

# print("Missing values before cleaning:")
# print(df.isnull().sum())

# # Remove rows containing missing values
# df.dropna(inplace=True)

# print("\nDataset shape after cleaning:")
# print(df.shape)

# print("\nMissing values after cleaning:")
# print(df.isnull().sum().sum())


# SECOND

import pandas as pd

columns = [
    "age", "workclass", "fnlwgt", "education",
    "education_num", "marital_status", "occupation",
    "relationship", "race", "sex", "capital_gain",
    "capital_loss", "hours_per_week", "native_country",
    "income"
]


def load_data(file_path):
    df = pd.read_csv(
        file_path,
        header=None,
        names=columns,
        skipinitialspace=True
    )
    return df


def clean_data(df):
    df = df.replace("?", pd.NA)
    df = df.dropna()
    return df


if __name__ == "__main__":
    df = load_data("data/raw/adult.csv")
    cleaned_df = clean_data(df)

    print("Original shape:", df.shape)
    print("Cleaned shape:", cleaned_df.shape)
    print("Removed rows:", len(df) - len(cleaned_df))
    print("Missing values:", cleaned_df.isnull().sum().sum())