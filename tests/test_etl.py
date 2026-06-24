import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

def test_no_null_values():
    
    df = pd.read_csv(
        BASE_DIR / "data" / "processed" / "cleaned_customer.csv"
    )

    assert df.isnull().sum().sum() == 0 
    print("Test Passed: No null values found in the cleaned dataset")
