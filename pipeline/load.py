import sqlite3
from pipeline.clean import load_data, clean_data


def save_to_database(df, db_path):
    with sqlite3.connect(db_path) as conn:
        df.to_sql(
            "adult_income",
            conn,
            if_exists="replace",
            index=False
        )


if __name__ == "__main__":
    df = load_data("data/raw/adult.csv")
    cleaned_df = clean_data(df)

    save_to_database(cleaned_df, "data/adult.db")

    print("Data successfully stored in SQLite.")
    print("Records stored:", len(cleaned_df))