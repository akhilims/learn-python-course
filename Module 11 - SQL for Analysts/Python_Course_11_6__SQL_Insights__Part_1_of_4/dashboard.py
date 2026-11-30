import pandas as pd
import streamlit as st
qa = pd.read_csv("insights.csv")
qa = qa.set_index("question").answer
st.title("Is India's power getting cleaner?")
c1, c2, c3 = st.columns(3)
c1.metric("Coal 2024 %", qa["Coal 2024 %"])
c2.metric("Solar 2024 %", qa["Solar 2024 %"])
c3.metric("Top solar", qa["Top solar state"])
mix = qa[qa.index.str.endswith("2024 %")]
st.bar_chart(mix.astype(float))
st.caption("Share of generation, 2024")
