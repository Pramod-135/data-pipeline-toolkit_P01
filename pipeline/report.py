import sqlite3
import pandas as pd


def generate_report(db_path):
    with sqlite3.connect(db_path) as conn:

        total = pd.read_sql_query(
            "SELECT COUNT(*) AS total_records FROM adult_income",
            conn
        )

        averages = pd.read_sql_query(
            """SELECT
                ROUND(AVG(age), 2) AS average_age,
                ROUND(AVG(hours_per_week), 2) AS average_work_hours
            FROM adult_income""",
            conn
        )

        income = pd.read_sql_query(
            """SELECT income, COUNT(*) AS total
            FROM adult_income
            GROUP BY income""",
            conn
        )

        print("Total records:")
        print(total)

        print("\nAverage statistics:")
        print(averages)

        print("\nIncome distribution:")
        print(income)


if __name__ == "__main__":
    generate_report("data/adult.db")