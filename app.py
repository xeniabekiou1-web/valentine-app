import numpy as np
import matplotlib.pyplot as plt
import streamlit as st

st.set_page_config(page_title="💘 Valentine?", page_icon="💘")

st.markdown("## 💌")
st.markdown("### Will you be my valentine?")
choice = st.radio("", ["Yes ✅", "No ❌"], horizontal=True)

def draw_heart():
    t = np.linspace(0, 2*np.pi, 2000)
    x = 16 * (np.sin(t) ** 3)
    y = 13*np.cos(t) - 5*np.cos(2*t) - 2*np.cos(3*t) - np.cos(4*t)
    fig, ax = plt.subplots()
    ax.plot(x, y, linewidth=4)
    ax.set_aspect("equal", "box")
    ax.axis("off")
    return fig

def draw_rose(k=6):
    theta = np.linspace(0, 2*np.pi, 4000)
    r = np.cos(k * theta)
    x = r * np.cos(theta)
    y = r * np.sin(theta)
    fig, ax = plt.subplots()
    ax.plot(x, y, linewidth=4)
    ax.set_aspect("equal", "box")
    ax.axis("off")
    return fig

st.divider()

if choice.startswith("Yes"):
    st.success("Awww 🥹❤️")
    st.pyplot(draw_heart())
    st.markdown("### I love you.")
    st.balloons()
else:
    st.info("Okay… you still get a rose 🌹")
    k = st.slider("Rose style (k)", 2, 12, 6)
    st.pyplot(draw_rose(k=k))
    st.markdown("### Have a rose anyway.")
