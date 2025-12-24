import streamlit as st
import pandas as pd

st.set_page_config(page_title="Static Table Test", layout="wide")

st.title("Static Category Table – Diagnostic Test")

# Static dataframe
data = {
    "Category ID": [1, 2, 3, 4, 5, 6, 7],
    "Category Description": [
        "Finance",
        "Legal",
        "Marketing",
        "Operations",
        "Quality",
        "Technology",
        "Trust",
    ],
}
df = pd.DataFrame(data)

st.write("Below is a static dataframe. It should look identical on every PC.")
st.dataframe(df)

st.write("Static table (no scrolling):")
st.table(df)
