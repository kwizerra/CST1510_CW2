import streamlit as st

# Helper functions from our own files in the app_model folder
from app_model.db import connect_database # opens the SQLite databse
from app_model.records import count_records, get_all_records, get_columns, search_records 
from app_model.session import require_login # blocks the page if not logged in

st.set_page_config(page_title="Data", layout="wide")
require_login() # logged out? the page stops here with a warning

st.title("Data")
conn = connect_database()

# Load every row from the records table into a df
try:
    df = get_all_records(conn)
except Exception:          # the records table does not exist yet
    st.info("The database has no data yet. Run `python load_data.py` in the terminal first.")
    st.stop()               # stop the page here so nothing below breaks

# search
left, right = st.columns([1, 2])
search_column = left.selectbox("Search in column", get_columns(conn))
search_text = right.text_input("Contains")
if search_text:
    df = search_records(conn, search_column, search_text)

# Continent filter -NEW-
continents = sorted(df["continent"].dropna().unique()) #
chosen = st.multiselect("Continent", continents, default=continents)
df = df[df["continent"].isin(chosen)]

#  slider widget and table
if df.empty:
    st.warning("No rows match these filter.")
    st.stop()
st.subheader("Filter by cases")
min_cases = st.slider("Minimum cases",0,int(df["cases"].max()),0)
df = df[df["cases"]>=min_cases]

# sort
sort_column = st.selectbox("Sort by", df.columns)
largest_first = st.checkbox("Largest first", value=True)
df = df.sort_values(sort_column, ascending=not largest_first)

a, b, c = st.columns(3) 
a.metric("Total cases", f"{df['cases'].sum():,}")
b.metric("Total deaths", f"{df['deaths'].sum():,}")
c.metric("Countries", len(df))

st.caption(f"Showing {len(df)} of {count_records(conn)} rows") # Shows how many rows are displayed out of the total in the database
st.dataframe(df, hide_index=True) # the table without the index Column
conn.close() # close the database connection