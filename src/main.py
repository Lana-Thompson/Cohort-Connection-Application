"""Cohort Connect – multi-page Streamlit app with accounts.
Run with: streamlit run src/main.py
"""

import streamlit as st

from data_layer import (
    accept_and_solve,
    add_question,
    connect,
    list_profiles,
    list_questions,
    list_suggested_for,
    login_user,
    register_user,
)
from study_groups import show_study_groups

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

if "user" not in st.session_state:
    st.session_state.user = None

st.title("Cohort Connect")


def show_auth():
    st.sidebar.header("Account")
    if st.session_state.user:
        st.sidebar.write(f"Logged in as **{st.session_state.user['name']}**")
        if st.sidebar.button("Log out"):
            st.session_state.user = None
            st.rerun()
    else:
        tab1, tab2 = st.sidebar.tabs(["Login", "Register"])
        with tab1:
            with st.form("login_form"):
                u = st.text_input("Username")
                p = st.text_input("Password", type="password")
                if st.form_submit_button("Log in"):
                    try:
                        user = login_user(conn, u, p)
                        st.session_state.user = user
                        st.rerun()
                    except ValueError as e:
                        st.error(str(e))
        with tab2:
            with st.form("register_form", clear_on_submit=True):
                u = st.text_input("Username")
                p = st.text_input("Password", type="password")
                name = st.text_input("Display name")
                cohort = st.selectbox(
                    "Cohort", COHORTS, index=None, placeholder="Choose your cohort"
                )
                topics = st.multiselect("Topics you can help with", TOPICS)
                interests = st.text_input("Interests outside Marcy (optional)")
                if st.form_submit_button("Create account"):
                    try:
                        register_user(conn, u, p, name, cohort, topics, interests)
                        st.success("Account created. You can now log in.")
                    except ValueError as e:
                        st.error(str(e))


show_auth()

if not st.session_state.user:
    st.info("Please log in or register using the sidebar to continue.")
    st.stop()

# ---------- Logged-in experience ----------
user = st.session_state.user

page = st.sidebar.radio(
    "Go to",
    ["Fellows List", "Help Board", "Study Groups"],
    index=0,
)

if page == "Fellows List":
    st.header("All fellows")
    profiles = list_profiles(conn)
    if not profiles:
        st.write("No profiles yet.")
    for p in profiles:
        st.text(f"{p['name']} ({p['cohort']})")
        st.text("Can help with: " + ", ".join(p["topics"]))
        if p["interests"]:
            st.text("Interests: " + p["interests"])
        st.divider()

elif page == "Help Board":
    st.header("Help Board")

    # Post a question (pre-filled with logged-in user)
    with st.form("question_form", clear_on_submit=True):
        st.subheader("Post a question")
        st.write(f"Posting as **{user['name']}** ({user['cohort']})")
        q_topic = st.selectbox(
            "Topic", TOPICS, index=None, placeholder="Choose a topic"
        )
        q_text = st.text_area("Question")
        q_submitted = st.form_submit_button("Post question")

    if q_submitted:
        try:
            suggested = add_question(
                conn, user["name"], user["cohort"], q_topic, q_text
            )
            if suggested:
                st.success(f"Question posted. Suggested to: {', '.join(suggested)}")
            else:
                st.success("Question posted. No one currently lists that topic.")
        except ValueError as error:
            st.error(str(error))

    # Questions suggested to the logged-in user
    st.subheader(f"Questions suggested to {user['name']}")
    suggested_qs = list_suggested_for(conn, user["name"])
    if not suggested_qs:
        st.write("None right now.")
    for q in suggested_qs:
        st.write(f"**{q['asker_name']}** ({q['asker_cohort']}) — {q['topic']}")
        st.write(q["question_text"])
        response = st.text_area("Your response", key=f"resp_{q['id']}")
        if st.button("Accept & solve", key=f"solve_{q['id']}"):
            try:
                accept_and_solve(conn, q["id"], user["name"], response)
                st.success("Marked as solved.")
                st.rerun()
            except ValueError as error:
                st.error(str(error))
        st.divider()

    # All questions
    st.subheader("All questions")
    all_qs = list_questions(conn)
    if not all_qs:
        st.write("No questions yet.")
    for q in all_qs:
        status_label = q["status"].upper()
        st.write(
            f"**[{status_label}]** {q['asker_name']} ({q['asker_cohort']}) — {q['topic']}"
        )
        st.write(q["question_text"])
        if q["status"] == "solved":
            st.write(f"*Solved by {q['accepted_by']}*: {q['response']}")
        elif q["suggested_to"]:
            st.caption(f"Suggested to: {', '.join(q['suggested_to'])}")
        st.divider()

elif page == "Study Groups":
    show_study_groups(conn, user, TOPICS)

conn.close()
