"""Load the Canadian Superstore sales data into an in-memory DuckDB database."""
from pathlib import Path
from urllib.request import urlretrieve

import duckdb
import pandas as pd

DATA_URL = "https://raw.githubusercontent.com/curran/data/gh-pages/superstoreSales/superstoreSales.csv"
DATA_PATH = Path(__file__).resolve().parents[1] / "data" / "superstore_sales.csv"
SQL_DIR = Path(__file__).resolve().parents[1] / "sql"


def load_orders(path: Path = DATA_PATH) -> pd.DataFrame:
    if not path.exists():
        path.parent.mkdir(parents=True, exist_ok=True)
        urlretrieve(DATA_URL, path)
    # The source file uses old Mac line endings and Latin-1 encoding
    df = pd.read_csv(path, lineterminator="\r", encoding="latin1")
    df = df.dropna(subset=["Order ID"])  # trailing blank line in the source file
    df.columns = [c.strip().lower().replace(" ", "_").replace("-", "_") for c in df.columns]
    df = df.rename(columns={"ship_date1": "ship_date"}) if "ship_date1" in df else df
    df["order_date"] = pd.to_datetime(df["order_date"], format="%m/%d/%Y")
    df["ship_date"] = pd.to_datetime(df["ship_date"], format="%m/%d/%Y")
    df["province"] = df["province"].replace({"Saskachewan": "Saskatchewan"})  # fix source typo
    return df


def connect(df: pd.DataFrame | None = None) -> duckdb.DuckDBPyConnection:
    con = duckdb.connect()
    con.register("orders_df", load_orders() if df is None else df)
    con.execute("CREATE TABLE orders AS SELECT * FROM orders_df")
    return con


def run_sql(con, name: str) -> pd.DataFrame:
    return con.execute((SQL_DIR / f"{name}.sql").read_text()).df()
