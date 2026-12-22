import pandas as pd

def combine_two_tables(Person: pd.DataFrame, Address: pd.DataFrame) -> pd.DataFrame:
    df = pd.merge(Person,Address,on="personId", how="left")
    return df[["firstName", "lastName", "city", "state"]]