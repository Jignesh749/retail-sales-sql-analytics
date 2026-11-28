import pandas as pd

from src.db import connect, run_sql


def _tiny():
    return pd.DataFrame({
        "order_id": [1, 1, 2, 3], "order_date": pd.to_datetime(["2011-01-05", "2011-01-05", "2012-03-01", "2012-07-01"]),
        "ship_date": pd.to_datetime(["2011-01-06", "2011-01-07", "2012-03-03", "2012-07-01"]),
        "sales": [100.0, 50.0, 200.0, 300.0], "profit": [10.0, -5.0, 40.0, 30.0], "discount": [0.0, 0.05, 0.1, 0.02],
        "customer_name": ["A", "A", "B", "A"], "province": ["Ontario", "Ontario", "Quebec", "Ontario"],
        "product_category": ["X", "X", "Y", "Y"], "product_sub_category": ["x1", "x2", "y1", "y1"],
        "ship_mode": ["Air"] * 4, "order_priority": ["High"] * 4, "shipping_cost": [1.0, 1.0, 2.0, 3.0],
    })


def test_yearly_kpis_and_yoy():
    out = run_sql(connect(_tiny()), "01_kpis_by_year")
    assert out["revenue"].tolist() == [150, 500]
    assert round(out["revenue_yoy_pct"].iloc[1], 1) == 233.3


def test_province_shares_sum_to_100():
    out = run_sql(connect(_tiny()), "02_province_performance")
    assert abs(out["share_of_revenue_pct"].sum() - 100) < 0.2


def test_full_dataset_loads():
    con = connect()
    n = con.execute("SELECT COUNT(*) FROM orders").fetchone()[0]
    assert n > 8000
    assert con.execute("SELECT COUNT(*) FROM orders WHERE province = 'Saskachewan'").fetchone()[0] == 0
