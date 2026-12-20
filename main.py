from pipeline.clean import load_data, clean_data
from pipeline.load import save_to_database
from pipeline.report import generate_report


def main():
    file_path = "data/raw/adult.csv"
    db_path = "data/adult.db"

    print("Starting ETL pipeline...")

    # Extract
    df = load_data(file_path)
    print("Records extracted:", len(df))

    # Transform
    cleaned_df = clean_data(df)
    print("Records cleaned:", len(cleaned_df))
    print("Records removed:", len(df) - len(cleaned_df))

    # Load
    save_to_database(cleaned_df, db_path)
    print("Data stored successfully.")

    # Report
    print("\n--- Dataset Summary ---")
    generate_report(db_path)

    print("\nPipeline completed successfully.")


if __name__ == "__main__":
    main()