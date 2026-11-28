"""Interactive sales dashboard.  Run:  streamlit run dashboard.py"""
import duckdb
import plotly.express as px
import streamlit as st

from src.db import load_orders

st.set_page_config(page_title="Superstore Sales Dashboard", page_icon="🛒", layout="wide")
st.title("🛒 Canadian Superstore Sales Dashboard")


@st.cache_data
def data():
    return load_orders()


df = data()
with st.sidebar:
    years = st.multiselect("Year", sorted(df.order_date.dt.year.unique()), default=sorted(df.order_date.dt.year.unique()))
    provinces = st.multiselect("Province", sorted(df.province.unique()), default=sorted(df.province.unique()))
    segments = st.multiselect("Customer segment", sorted(df.customer_segment.unique()), default=sorted(df.customer_segment.unique()))

f = df[df.order_date.dt.year.isin(years) & df.province.isin(provinces) & df.customer_segment.isin(segments)]
if f.empty:
    st.warning("No data for these filters.")
    st.stop()

k1, k2, k3, k4 = st.columns(4)
k1.metric("Revenue", f"${f.sales.sum():,.0f}")
k2.metric("Profit", f"${f.profit.sum():,.0f}")
k3.metric("Margin", f"{100 * f.profit.sum() / f.sales.sum():.1f}%")
k4.metric("Orders", f"{f.order_id.nunique():,}")

monthly = duckdb.sql(
    "SELECT DATE_TRUNC('month', order_date) AS month, SUM(sales) AS revenue, SUM(profit) AS profit FROM f GROUP BY 1 ORDER BY 1"
).df()
st.plotly_chart(px.line(monthly, x="month", y=["revenue", "profit"], title="Monthly revenue and profit"), width="stretch")

c1, c2 = st.columns(2)
by_prov = f.groupby("province", as_index=False)[["sales", "profit"]].sum().sort_values("sales")
c1.plotly_chart(px.bar(by_prov, x="sales", y="province", orientation="h", color="profit", title="Revenue by province (colour = profit)",
                       color_continuous_scale="RdBu"), width="stretch")
by_sub = f.groupby(["product_category", "product_sub_category"], as_index=False)["profit"].sum()
c2.plotly_chart(px.treemap(by_sub, path=["product_category", "product_sub_category"], values=by_sub.profit.clip(lower=0),
                           color="profit", color_continuous_scale="RdBu", title="Profit by category"), width="stretch")

st.subheader("Top 10 customers")
st.dataframe(f.groupby("customer_name")[["sales", "profit"]].sum().sort_values("sales", ascending=False).head(10).round(0))
