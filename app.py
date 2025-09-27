import streamlit as st
import pandas as pd
import numpy as np

st.title('🚀 Demo Streamlit su Cloud')
st.text('App deployata su Streamlit Community Cloud!')

# Logica della tua app...
chart_data = pd.DataFrame(
   np.random.randn(20, 3),
   columns=['a', 'b', 'c']
)
st.line_chart(chart_data)