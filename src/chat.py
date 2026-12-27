"""The Huddle: a near-live text chat room for each interest category."""

import streamlit as st

from data_layer import add_message, connect, joined_categories, list_messages


@st.fragment(run_every=3)  # reloads only the messages every 3 seconds
def show_messages(category):
    conn = connect()  # a new connection, because this reruns on its own
    messages = list_messages(conn, category)
    conn.close()
    with st.container(height=420):
        if not messages:
            st.write("It's quiet in here. Say hello.")
        for m in messages:
            with st.chat_message("user"):
                st.caption(f"{m['name']} · {m['cohort']}")
                st.text(m["message"])  # plain text, never formatting or HTML


def show_chat(conn, user):
    st.header("💬 The Huddle")
    rooms = joined_categories(conn, user["id"])
    if not rooms:
        st.write("Pick an interest on The Spark Board to join a chat room.")
        return
    room = st.selectbox("Room", rooms)
    text = st.chat_input("Message the room", max_chars=300)
    if text:
        add_message(conn, user["id"], room, text)
    show_messages(room)
