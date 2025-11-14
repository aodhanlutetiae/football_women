import streamlit as st
import pandas as pd
# import functions from separate utils.py file
# from utils import load_data, get_shop, median

# layout and titling
st.set_page_config(layout="wide")
st.title("Attendance at women's football")

# sidebar titling
with st.sidebar:
    st.header('Football data')
    st.write("How big are audiences?")

# assign data to df
# load data and create column for Year
df = pd.read_csv('attendance_data.csv')

# title bar chart then show by calling function in utils.py, and add divider
st.header('Fans')

df['year'] = df['year'].astype(str)
df = df.set_index('year')

st.line_chart(df['attendance'])

st.bar_chart(df['attendance'])

# show table (filtered or not)
st.table(df)

# import full df
df2 = pd.read_csv('ewf_matches.csv')
df2 = df2.dropna(subset=['attendance'])
df2['year'] = df2['date'].str[:4]
df2['attendance'] = df2['attendance'].str.replace(',', '').astype(int)

st.bar_chart(df2.groupby('year').division.count())
st.table(df2.groupby('year').division.count())