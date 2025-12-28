import pandas as pd

def load_data(path: str) -> pd.DataFrame:
    try:
        df = pd.read_csv(path)
        return df
    except FileNotFoundError:
        raise FileNotFoundError(f"File not found: {path}")

def basic_cleaning(df: pd.DataFrame) -> pd.DataFrame:
    """
    Perform basic cleaning:
    - drop duplicate rows
    - report missing values
    """
    df = df.copy()

    # Drop duplicates
    before = df.shape[0]
    df = df.drop_duplicates()
    after = df.shape[0]

    print(f"Dropped {before - after} duplicate rows")

    # Missing values summary
    missing = df.isnull().sum()
    missing = missing[missing > 0]

    if not missing.empty:
        print("Missing values per column:")
        print(missing)
    else:
        print("No missing values found")

    return df
