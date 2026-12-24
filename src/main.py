"""The profile page. Run with: streamlit run src/main.py"""

import streamlit as st

from data_layer import add_profile, connect, list_profiles

COHORTS = ["SWE F26 Telos", "SWE F26 Allagi", "DA F26"]
TOPICS = [
    "Variables",
    "Data Types",
    "Operators",
    "Lists",
    "Dictionaries",
    "Conditionals",
    "Loops",
    "Functions",
    "Classes",
    "Instances",
    "Attributes",
    "Methods",
    "Inheritance",
    "Polymorphism",
    "Decorators",
    "Closures",
    "Composition",
    "Testing",
    "Debugging",
    "System Design",
]

conn = connect()

st.title("Cohort Connect")
st.write("Find fellows in other cohorts who can help you.")

with st.form("profile"):
    st.subheader("Create your profile")
    name = st.text_input("Name")
    cohort = st.selectbox(
        "Cohort", COHORTS, index=None, placeholder="Choose your cohort"
    )
    topics = st.multiselect("Topics you can help with", TOPICS)
    interests = st.text_input("Interests outside Marcy (optional)")
    submitted = st.form_submit_button("Save profile")

if submitted:
    try:
        add_profile(conn, name, cohort, topics, interests)
        st.success("Profile saved.")
    except ValueError as error:
        st.error(str(error))

st.subheader("Fellows")
profiles = list_profiles(conn)
if not profiles:
    st.write("No profiles yet. Add yours above.")
for p in profiles:
    # st.text shows typed words as plain text, not as formatting.
    st.text(f"{p['name']} ({p['cohort']})")
    st.text("Can help with: " + ", ".join(p["topics"]))
    if p["interests"]:
        st.text("Interests: " + p["interests"])
    st.divider()

conn.close()
