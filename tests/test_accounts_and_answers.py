import pytest

from src.data_layer import (accept_and_solve, add_question, connect,
                            list_questions, login_user, register_user)


@pytest.fixture
def conn():
    conn = connect(":memory:")
    register_user(conn, "ana", "secret1", "Ana", "DA F26", ["Loops"])
    return conn


@pytest.mark.parametrize("username, password", [
    ("ana", "wrong-password"),
    ("nobody", "secret1"),
])
def test_bad_sign_in_is_refused(conn, username, password):
    with pytest.raises(ValueError):
        login_user(conn, username, password)


def test_duplicate_username_is_rejected(conn):
    with pytest.raises(ValueError, match="taken"):
        register_user(conn, " ANA ", "secret2", "Other", "DA F26", ["Loops"])


def test_short_password_is_rejected(conn):
    with pytest.raises(ValueError, match="6 characters"):
        register_user(conn, "bo", "12345", "Bo", "DA F26", ["Loops"])


def ask(conn):
    ana = login_user(conn, "ana", "secret1")["id"]
    add_question(conn, ana, "Loops", "How do they work?")
    return list_questions(conn)[0]["id"]


def test_answering_marks_a_question_solved(conn):
    accept_and_solve(conn, ask(conn), "Bo", "Use a for loop.")
    question = list_questions(conn)[0]
    assert question["status"] == "solved"
    assert question["accepted_by"] == "Bo"
    assert question["response"] == "Use a for loop."


def test_blank_answer_leaves_the_question_open(conn):
    question_id = ask(conn)
    with pytest.raises(ValueError):
        accept_and_solve(conn, question_id, "Bo", "   ")
    assert list_questions(conn)[0]["status"] == "open"
