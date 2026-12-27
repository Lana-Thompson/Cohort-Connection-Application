"""The Group Boards page: one board per interest category, with a weekly prompt."""

from datetime import date
from html import escape

import streamlit as st

from data_layer import (
    INTEREST_CATEGORIES,
    REACTIONS,
    add_post,
    add_reply,
    connect,
    count_reactions,
    joined_categories,
    list_posts,
    list_replies,
    save_interests,
    toggle_reaction,
)

PROMPTS = {
    "Creative Hobbies": [
        "What are you making right now?",
        "What craft do you want to try?",
        "What inspired you lately?",
    ],
    "Music & Entertainment": [
        "What song is on repeat?",
        "What show would you recommend?",
        "What was your best concert or movie night?",
    ],
    "Sports & Activities": [
        "How did you stay active this week?",
        "What sport do you want to learn?",
        "Who wants a workout or game partner?",
    ],
    "Food & Lifestyle": [
        "What's your favorite coffee or food spot?",
        "What did you cook or bake lately?",
        "What's your best thrift find?",
    ],
    "Games & Social": [
        "What game are you playing?",
        "What would you bring to a game night?",
        "What's a great two-player game?",
    ],
    "Outdoors & Adventure": [
        "Where's your favorite place outside?",
        "What trip is on your wish list?",
        "Who's up for a nature walk?",
    ],
}


def weekly_prompt(category, today):
    """Pick this week's prompt. It changes each Monday."""
    week_number = (today.toordinal() - 1) // 7  # day 1 was a Monday
    options = PROMPTS[category]
    return options[week_number % len(options)]


def pick_interests(saved=(), key="interests"):
    """One collapsible section per category. Returns everything picked."""
    chosen = []
    for category, options in INTEREST_CATEGORIES.items():
        with st.expander(category):
            chosen += st.multiselect(
                category,
                options,
                default=[i for i in options if i in saved],
                key=f"{key}_{category}",
                label_visibility="collapsed",
            )
    return chosen


NOTE_COLORS = ["#fff3a3", "#ffd1dc", "#c8f0c0", "#c5e3ff", "#e6d4ff"]


def react(user_id, post_id, emoji):
    toggle_reaction(connect(), user_id, post_id, emoji)


def show_note(conn, user, post):
    """Draw one post as a sticky note with reactions and replies."""
    color = NOTE_COLORS[post["id"] % len(NOTE_COLORS)]
    # escape() shows typed text as text, so nobody can inject their own HTML.
    st.markdown(
        f'<div style="background:{color};color:#222;padding:16px;'
        "border-radius:4px;min-height:150px;box-shadow:2px 3px 8px #0004;"
        'white-space:pre-wrap;overflow-wrap:anywhere">'
        f"<div>{escape(post['message']).replace(chr(10), '<br>')}</div><br>"
        f"<small><b>{escape(post['name'])}</b> · {escape(post['cohort'])}</small>"
        "</div>",
        unsafe_allow_html=True,
    )
    counts = count_reactions(conn, post["id"])
    for column, emoji in zip(st.columns(len(REACTIONS)), REACTIONS):
        column.button(
            f"{emoji} {counts.get(emoji, 0)}",
            key=f"react_{post['id']}_{emoji}",
            on_click=react,
            args=(user["id"], post["id"], emoji),
        )

    replies = list_replies(conn, post["id"])
    with st.expander(f"Replies ({len(replies)})"):
        for reply in replies:
            st.text(f"{reply['name']}: {reply['message']}")
        with st.form(f"reply_{post['id']}", clear_on_submit=True):
            text = st.text_input("Your reply", max_chars=300)
            if st.form_submit_button("Reply"):
                try:
                    add_reply(conn, user["id"], post["id"], text)
                    st.rerun()
                except ValueError as error:
                    st.error(str(error))


def show_group_boards(conn, user):
    st.header("Group Boards")

    if st.toggle("Change my interests"):
        saved = (
            conn.execute("SELECT interests FROM users WHERE id = ?", (user["id"],))
            .fetchone()[0]
            .split(",")
        )
        with st.form("interests"):
            chosen = pick_interests(saved, key="boards")
            if st.form_submit_button("Save interests"):
                save_interests(conn, user["id"], chosen)
                st.success("Saved.")

    boards = joined_categories(conn, user["id"])
    if not boards:
        st.write("Pick at least one interest to join a board.")
        return
    category = st.selectbox("Choose a board", boards)
    st.info("This week: " + weekly_prompt(category, date.today()))

    with st.form("new_post", clear_on_submit=True):
        message = st.text_area("Your note", max_chars=300)
        submitted = st.form_submit_button("Stick it on the board")

    if submitted:
        try:
            add_post(conn, user["id"], category, message)
        except ValueError as error:
            st.error(str(error))

    st.button("🔄 Refresh")  # any click reloads the newest notes

    posts = list_posts(conn, category)
    if not posts:
        st.write("No notes yet. Be the first.")
    for start in range(0, len(posts), 3):  # three notes per row
        for column, post in zip(st.columns(3), posts[start : start + 3]):
            with column:
                show_note(conn, user, post)


"""The The Spark Board page: one board per interest category, with a weekly prompt."""

from datetime import date
from html import escape

import streamlit as st

from data_layer import (
    INTEREST_CATEGORIES,
    REACTIONS,
    add_post,
    add_reply,
    connect,
    count_reactions,
    joined_categories,
    list_posts,
    list_replies,
    save_interests,
    toggle_reaction,
)

PROMPTS = {
    "Creative Hobbies": [
        "What are you making right now?",
        "What craft do you want to try?",
        "What inspired you lately?",
    ],
    "Music & Entertainment": [
        "What song is on repeat?",
        "What show would you recommend?",
        "What was your best concert or movie night?",
    ],
    "Sports & Activities": [
        "How did you stay active this week?",
        "What sport do you want to learn?",
        "Who wants a workout or game partner?",
    ],
    "Food & Lifestyle": [
        "What's your favorite coffee or food spot?",
        "What did you cook or bake lately?",
        "What's your best thrift find?",
    ],
    "Games & Social": [
        "What game are you playing?",
        "What would you bring to a game night?",
        "What's a great two-player game?",
    ],
    "Outdoors & Adventure": [
        "Where's your favorite place outside?",
        "What trip is on your wish list?",
        "Who's up for a nature walk?",
    ],
}


def weekly_prompt(category, today):
    """Pick this week's prompt. It changes each Monday."""
    week_number = (today.toordinal() - 1) // 7  # day 1 was a Monday
    options = PROMPTS[category]
    return options[week_number % len(options)]


def pick_interests(saved=(), key="interests"):
    """One collapsible section per category. Returns everything picked."""
    chosen = []
    for category, options in INTEREST_CATEGORIES.items():
        with st.popover(category, use_container_width=True):
            chosen += st.multiselect(
                category,
                options,
                default=[i for i in options if i in saved],
                key=f"{key}_{category}",
                label_visibility="collapsed",
            )
    return chosen


NOTE_COLORS = ["#fff3a3", "#ffd1dc", "#c8f0c0", "#c5e3ff", "#e6d4ff"]


def react(user_id, post_id, emoji):
    toggle_reaction(connect(), user_id, post_id, emoji)


def show_note(conn, user, post):
    """Draw one post as a sticky note with reactions and replies."""
    color = NOTE_COLORS[post["id"] % len(NOTE_COLORS)]
    # escape() shows typed text as text, so nobody can inject their own HTML.
    st.markdown(
        f'<div style="background:{color};color:#222;padding:16px;'
        "border-radius:4px;min-height:150px;box-shadow:2px 3px 8px #0004;"
        'white-space:pre-wrap;overflow-wrap:anywhere">'
        f"<div>{escape(post['message']).replace(chr(10), '<br>')}</div><br>"
        f"<small><b>{escape(post['name'])}</b> · {escape(post['cohort'])}</small>"
        "</div>",
        unsafe_allow_html=True,
    )
    counts = count_reactions(conn, post["id"])
    for column, emoji in zip(st.columns(len(REACTIONS)), REACTIONS):
        column.button(
            f"{emoji} {counts.get(emoji, 0)}",
            key=f"react_{post['id']}_{emoji}",
            on_click=react,
            args=(user["id"], post["id"], emoji),
        )

    replies = list_replies(conn, post["id"])
    with st.expander(f"Replies ({len(replies)})"):
        for reply in replies:
            st.text(f"{reply['name']}: {reply['message']}")
        with st.form(f"reply_{post['id']}", clear_on_submit=True):
            text = st.text_input("Your reply", max_chars=300)
            if st.form_submit_button("Reply"):
                try:
                    add_reply(conn, user["id"], post["id"], text)
                    st.rerun()
                except ValueError as error:
                    st.error(str(error))


def show_group_boards(conn, user):
    st.header("The Spark Board")

    if st.toggle("Change my interests"):
        saved = (
            conn.execute("SELECT interests FROM users WHERE id = ?", (user["id"],))
            .fetchone()[0]
            .split(",")
        )
        with st.form("interests"):
            chosen = pick_interests(saved, key="boards")
            if st.form_submit_button("Save interests"):
                save_interests(conn, user["id"], chosen)
                st.success("Saved.")

    boards = joined_categories(conn, user["id"])
    if not boards:
        st.write("Pick at least one interest to join a board.")
        return
    category = st.selectbox("Choose a board", boards)
    st.info("This week: " + weekly_prompt(category, date.today()))

    with st.form("new_post", clear_on_submit=True):
        message = st.text_area("Your note", max_chars=300)
        submitted = st.form_submit_button("Stick it on the board")

    if submitted:
        try:
            add_post(conn, user["id"], category, message)
        except ValueError as error:
            st.error(str(error))

    st.button("🔄 Refresh")  # any click reloads the newest notes

    posts = list_posts(conn, category)
    if not posts:
        st.write("No notes yet. Be the first.")
    for start in range(0, len(posts), 3):  # three notes per row
        for column, post in zip(st.columns(3), posts[start : start + 3]):
            with column:
                show_note(conn, user, post)
