# interactive_plot.py
import streamlit as st
import matplotlib.pyplot as plt
import numpy as np

freq = st.slider("Frequency:", 1, 10, 3)

fig, ax = plt.subplots()
x = np.linspace(0, 2*np.pi, 100)
ax.plot(x, np.sin(freq * x))
st.pyplot(fig)