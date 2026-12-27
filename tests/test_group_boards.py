from datetime import datetime

import pytest

from src.data_layer import (
    add_post,
    add_reply,
    connect,
    count_reactions,
    joined_categories,
    list_posts,
    list_replies,
    toggle_reaction,
    login_user,
    register_user,
)


@pytest.fixture
def conn():
    conn = connect(":memory:")
    register_user(conn, "ana", "secret1", "Ana", "DA F26", ["Loops"], "Trivia,Baking")
    return conn


def test_posts_stay_on_their_board_newest_first(conn):
    ana = login_user(conn, "ana", "secret1")["id"]
    add_post(conn, ana, "Games & Social", "first", now=datetime(2027, 1, 1))
    add_post(conn, ana, "Games & Social", "second", now=datetime(2027, 1, 2))
    add_post(conn, ana, "Food & Lifestyle", "other board")
    posts = list_posts(conn, "Games & Social")
    assert [p["message"] for p in posts] == ["second", "first"]


def test_blank_post_is_rejected(conn):
    ana = login_user(conn, "ana", "secret1")["id"]
    with pytest.raises(ValueError):
        add_post(conn, ana, "Games & Social", "   ")
    assert list_posts(conn, "Games & Social") == []


def test_cannot_post_on_a_board_you_did_not_join(conn):
    ana = login_user(conn, "ana", "secret1")["id"]
    assert joined_categories(conn, ana) == ["Food & Lifestyle", "Games & Social"]
    with pytest.raises(ValueError):
        add_post(conn, ana, "Creative Hobbies", "hello")
    assert list_posts(conn, "Creative Hobbies") == []


def test_replies_and_reactions(conn):
    ana = login_user(conn, "ana", "secret1")["id"]
    add_post(conn, ana, "Games & Social", "game night?")
    post = list_posts(conn, "Games & Social")[0]["id"]
    add_reply(conn, ana, post, " yes ")
    assert list_replies(conn, post) == [{"name": "Ana", "message": "yes"}]
    toggle_reaction(conn, ana, post, "❤️")
    assert count_reactions(conn, post) == {"❤️": 1}
    toggle_reaction(conn, ana, post, "❤️")  # a second tap removes it
    assert count_reactions(conn, post) == {}


def test_non_members_cannot_reply_or_react(conn):
    ana = login_user(conn, "ana", "secret1")["id"]
    add_post(conn, ana, "Games & Social", "game night?")
    post = list_posts(conn, "Games & Social")[0]["id"]
    register_user(conn, "bo", "secret2", "Bo", "DA F26", ["Loops"], "Painting")
    bo = login_user(conn, "bo", "secret2")["id"]
    with pytest.raises(ValueError):
        add_reply(conn, bo, post, "hi")
    with pytest.raises(ValueError):
        toggle_reaction(conn, bo, post, "❤️")


def test_members_from_different_cohorts_see_the_same_posts(conn):
    register_user(conn, "bo", "secret2", "Bo", "SWE F26 Telos", ["Loops"], "Trivia")
    bo = login_user(conn, "bo", "secret2")["id"]
    ana = login_user(conn, "ana", "secret1")["id"]
    add_post(conn, ana, "Games & Social", "game night?")
    post = list_posts(conn, "Games & Social")[0]["id"]
    add_reply(conn, bo, post, "I'm in")
    assert list_replies(conn, post) == [{"name": "Bo", "message": "I'm in"}]
