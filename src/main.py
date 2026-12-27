"""The Connective – multi-page Streamlit app with accounts.
Run with: streamlit run src/main.py
"""

import streamlit as st
from chat import show_chat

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
from group_boards import pick_interests, show_group_boards
from study_groups import show_study_groups
from style import show_banner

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

st.set_page_config(page_title="The Connective", page_icon="🤝")
conn = connect()

if "user" not in st.session_state:
    st.session_state.user = None

show_banner()


def show_auth():
    st.sidebar.header("Account")
    if st.session_state.user:
        st.sidebar.write(f"Logged in as **{st.session_state.user['name']}**")
        if st.sidebar.button("Log out"):
            st.session_state.user = None
            st.rerun()
    else:
        with st.sidebar.expander("🔑 Log in"):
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
        with st.sidebar.expander("✨ Register"):
            with st.form("register_form", clear_on_submit=True):
                u = st.text_input("Username")
                p = st.text_input("Password", type="password")
                name = st.text_input("Display name")
                cohort = st.selectbox(
                    "Cohort", COHORTS, index=None, placeholder="Choose your cohort"
                )
                topics = st.multiselect("Topics you can help with", TOPICS)
                st.write("Interests outside Marcy (optional)")
                interests = pick_interests(key="register")
                if st.form_submit_button("Create account"):
                    try:
                        register_user(
                            conn, u, p, name, cohort, topics, ",".join(interests)
                        )
                        st.success("Account created. You can now log in.")
                    except ValueError as e:
                        st.error(str(e))


show_auth()

if not st.session_state.user:
    st.info("Please log in or register using the sidebar to continue.")
    st.stop()

# ---------- Logged-in experience ----------
user = st.session_state.user

ICONS = {
    "Home": "🏠",
    "The Lifeline": "🛟",
    "The Spark Board": "📌",
    "The Huddle": "💬",
    "Study Groups": "📚",
    "Fellows List": "👥",
}
CARDS = {
    "The Lifeline": "Stuck? Ask a question, or rescue someone else.",
    "The Spark Board": "Sticky notes, weekly prompts and good vibes.",
    "Study Groups": "Pick a time and place, and learn together.",
    "The Huddle": "Chat with fellows who share your interests.",
}


def go_to(name):
    st.session_state.page = name


page = st.sidebar.radio(
    "Go to",
    list(ICONS),
    key="page",
    format_func=lambda name: f"{ICONS[name]} {name}",
)

if page == "Home":
    st.subheader(f"Welcome back, {user['name']} 👋")
    st.write("Where do you want to go today?")
    columns = st.columns(2) + st.columns(2)
    for column, (name, blurb) in zip(columns, CARDS.items()):
        with column.container(border=True):
            st.markdown(f"## {ICONS[name]}")
            st.write(blurb)
            st.button(
                name,
                key=f"home_{name}",
                on_click=go_to,
                args=(name,),
                type="primary",
                use_container_width=True,
            )

elif page == "Fellows List":
    st.header("Meet the fellows")
    profiles = list_profiles(conn)
    for cohort in COHORTS:
        members = [p for p in profiles if p["cohort"] == cohort]
        st.subheader(f"{cohort} · {len(members)}")
        if not members:
            st.caption("No one here yet.")
        for start in range(0, len(members), 2):  # two cards per row
            for column, p in zip(st.columns(2), members[start : start + 2]):
                with column.container(border=True):
                    st.markdown("#### 👤")
                    st.text(p["name"])
                    st.caption("Can help with")
                    st.text(", ".join(p["topics"]))
                    if p["interests"]:
                        st.caption("Into")
                        st.text(p["interests"].replace(",", ", "))

elif page == "The Lifeline":
    st.header("🛟 The Lifeline")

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
            suggested = add_question(conn, user["id"], q_topic, q_text)
            if suggested:
                st.success(f"Question posted. Suggested to: {', '.join(suggested)}")
            else:
                st.success("Question posted. No one currently lists that topic.")
        except ValueError as error:
            st.error(str(error))

    # Questions suggested to the logged-in user
    st.subheader(f"Questions suggested to {user['name']}")
    suggested_qs = list_suggested_for(conn, user["id"])
    if not suggested_qs:
        st.write("None right now.")
    for q in suggested_qs:
        with st.container(border=True):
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

    # All questions
    st.subheader("All questions")
    all_qs = list_questions(conn)
    if not all_qs:
        st.write("No questions yet.")
    for q in all_qs:
        with st.container(border=True):
            status_label = q["status"].upper()
            st.write(
                f"**[{status_label}]** {q['asker_name']} ({q['asker_cohort']}) — {q['topic']}"
            )
            st.write(q["question_text"])
            if q["status"] == "solved":
                st.write(f"*Solved by {q['accepted_by']}*: {q['response']}")
            elif q["suggested_to"]:
                st.caption(f"Suggested to: {', '.join(q['suggested_to'])}")

elif page == "Study Groups":
    show_study_groups(conn, user, TOPICS)

elif page == "The Spark Board":
    show_group_boards(conn, user)

elif page == "The Huddle":
    show_chat(conn, user)

conn.close()
