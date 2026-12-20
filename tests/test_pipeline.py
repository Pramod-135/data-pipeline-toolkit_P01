import sqlite3
import pandas as pd

from pipeline.clean import clean_data
from pipeline.load import save_to_database


def test_clean_data():
    df = pd.DataFrame({
        "age": [25, 30, 35],
        "workclass": ["Private", "?", "State-gov"]
    })

    result = clean_data(df)

    assert len(result) == 2
    assert result.isnull().sum().sum() == 0


def test_save_to_database(tmp_path):
    df = pd.DataFrame({
        "age": [25, 30],
        "income": ["<=50K", ">50K"]
    })

    db_path = tmp_path / "test.db"

    save_to_database(df, db_path)

    with sqlite3.connect(db_path) as conn:
        result = pd.read_sql_query(
            "SELECT * FROM adult_income", conn
        )

    assert len(result) == 2
    assert result["age"].tolist() == [25, 30]