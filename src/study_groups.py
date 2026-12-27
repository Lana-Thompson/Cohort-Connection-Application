"""The Study Groups page. main.py shows it only to logged-in fellows."""

import streamlit as st

from data_layer import add_study_group, connect, join_group, list_study_groups


def join(group_id, user_id):
    join_group(connect(), group_id, user_id)


def show_study_groups(conn, user, topics):
    st.header("Study Groups")

    with st.form("new_group"):
        st.subheader("Start a study group")
        topic = st.selectbox("Topic", topics, index=None)
        day = st.date_input("Date", value=None)
        time = st.time_input("Time", value=None)
        location = st.text_input("Location", placeholder="Room or video link")
        submitted = st.form_submit_button("Create group")

    if submitted:
        try:
            add_study_group(conn, user["id"], topic, day, time, location)
            st.success("Study group created.")
        except ValueError as error:
            st.error(str(error))

    st.subheader("Upcoming groups")
    groups = list_study_groups(conn)
    if not groups:
        st.write("No upcoming study groups yet.")
    for g in groups:
        with st.container(border=True):
            st.text(f"{g['topic']}: {g['starts_at']:%a %b %d, %I:%M %p}")
            st.text(f"Where: {g['location']}")
            st.text("Going: " + ", ".join(g["members"]))
            if user["id"] in g["member_ids"]:
                st.write("You're in this group.")
            else:
                st.button(
                    "Join",
                    key=f"join_{g['id']}",
                    on_click=join,
                    args=(g["id"], user["id"]),
                )
