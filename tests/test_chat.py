import pytest

from src.data_layer import (
    add_message,
    connect,
    list_messages,
    login_user,
    register_user,
)


@pytest.fixture
def conn():
    conn = connect(":memory:")
    register_user(conn, "ana", "secret1", "Ana", "DA F26", ["Loops"], "Trivia")
    return conn


def test_messages_show_oldest_first_and_blanks_are_skipped(conn):
    ana = login_user(conn, "ana", "secret1")["id"]
    for text in ["first", "   ", "second"]:
        add_message(conn, ana, "Games & Social", text)
    messages = list_messages(conn, "Games & Social")
    assert [m["message"] for m in messages] == ["first", "second"]


def test_cannot_message_a_room_you_did_not_join(conn):
    ana = login_user(conn, "ana", "secret1")["id"]
    with pytest.raises(ValueError):
        add_message(conn, ana, "Creative Hobbies", "hi")
    assert list_messages(conn, "Creative Hobbies") == []
