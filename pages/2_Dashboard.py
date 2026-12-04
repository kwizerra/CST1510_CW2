# Qn: Which continent has the highest death rate(death as a % of cases)?
import streamlit as st

from app_model.db import connect_database     # opens the SQLite database
from app_model.records import get_all_records # loads the records table as a DataFrame
from app_model.session import require_login   # blocks the page if not logged in

st.set_page_config(page_title="Dashboard", layout="wide")
require_login() # stops the page if someones logged out

st.title("Dashboard")
conn = connect_database()
df = get_all_records(conn) # collect records from the dataframe
conn.close()               # closes the database when done

if df.empty:
    st.info("The database is empty. Run `python load_data.py` in the terminal first.")
    st.stop()

# choose what to look at
text_columns = list(df.select_dtypes(exclude="number").columns) # columns holding text
number_columns = [c for c in df.select_dtypes("number").columns if c != "row_id"] # columns holding numeric values except row_id 

category = st.sidebar.selectbox("Group by (text column)", text_columns)
value = st.sidebar.selectbox("Measure (number column)", number_columns)

# filter
choices = sorted(df[category].dropna().unique())  # every value in the chosen column
chosen = st.sidebar.multiselect(f"Show these {category} values", choices, default=choices)
df = df[df[category].isin(chosen)].dropna(subset=[value]) # keeps the chosen rows, drops the rows missing the measure

if df.empty:
    st.warning("No rows match these filters.")
    st.stop()

# headline numbers
c1, c2, c3 = st.columns(3)
c1.metric("Rows", len(df))
c2.metric(f"Average {value}", round(df[value].mean(), 2))
c3.metric(f"Highest {value}", df[value].max())

# charts
left, right = st.columns(2)
left.subheader(f"Rows per {category}")
left.bar_chart(df[category].value_counts()) # how many rows are in each group
right.subheader(f"Average {value} per {category}")
right.bar_chart(df.groupby(category)[value].mean()) # average of the measure per group

# Top 10
st.subheader(f"Top 10 countries by : {value}")
top10 = df.nlargest(10, value) # the 10 rows with the biggest values
st.bar_chart(top10, x="country", y=value)

# Answer to the question: death rate per continent
st.subheader("Death rate by continent(%)")
by_continent = df.groupby("continent")[["deaths","cases"]].sum() # total deaths and cases per continent
by_continent["death_rate"] = by_continent['deaths']/by_continent['cases'] * 100 # deaths as % of cases
st.write(by_continent)
st.bar_chart(by_continent['death_rate']) # one bar per continent
top = by_continent['death_rate'].idxmax()
st.write("Highest death rate was found in", top) # name the continent with the highest death rate
st.metric("Highest death rate:", by_continent['death_rate'].max())