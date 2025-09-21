import streamlit as st
st.title("GK First App")



st.write("Hello! This is my first Streamlit app.")
name = st.text_input("Ghady")
import pandas as pd
import matplotlib.pyplot as plt

uploaded_file = st.file_uploader("tourist.csv", type="csv")
df = pd.read_csv(uploaded_file)
st.write("Data Preview:")

st.subheader("Data Preview")
st.dataframe(df.head())

if 'refArea' in df.columns:
    freq = df['refArea'].value_counts()

    fig, ax = plt.subplots(figsize=(10,5))
ax.bar(freq.index, freq.values, color='skyblue', edgecolor='black')
ax.set_xlabel("refArea")
ax.set_ylabel("Total number of hotels")
ax.set_title("Number of Hotels per refArea")
plt.xticks(rotation=45)
st.pyplot(fig)

st.subheader("Bar Chart (Streamlit)")
st.bar_chart(freq)

st.subheader("Line Chart of Cafes")
col_x = st.selectbox("refArea", df.columns)
col_y = st.selectbox("Total number of cafes", df.columns)

st.line_chart(df[[col_x, col_y]])
import streamlit as st

streamlit_run_app.py











