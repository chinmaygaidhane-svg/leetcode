import pandas as pd

def biggest_single_number(my_numbers: pd.DataFrame) -> pd.DataFrame:

    d = my_numbers["num"].value_counts()
    d = d[d == 1]

    if len(d) > 0:
        return pd.DataFrame({"num": [d.index.max()]})
    else:
        return pd.DataFrame({"num": [None]})