"""The app's look. Colors are in .streamlit/config.toml."""

import streamlit as st

CSS = """
<style>
.banner { background: linear-gradient(120deg, #6C4CF1, #C0489C);
          color: white; padding: 24px 28px; border-radius: 18px;
          margin-bottom: 20px; }
.banner h1 { color: white; margin: 0; padding: 0; }
.banner p { margin: 6px 0 0; }
.stButton button, .stFormSubmitButton button { border-radius: 999px; }
</style>
"""


def show_banner():
    st.markdown(CSS, unsafe_allow_html=True)
    st.markdown(
        '<div class="banner"><h1>🤝 Cohort Connect</h1>'
        "<p>Learn together. Find your people.</p></div>",
        unsafe_allow_html=True,
    )
