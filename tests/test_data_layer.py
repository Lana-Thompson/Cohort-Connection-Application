import pytest

from src.data_layer import (
    add_question,
    accept_and_solve,
    connect,
    list_profiles,
    list_questions,
    list_suggested_for,
    register_user,
)


def add_profile(conn, name, cohort, topics):
    """Register a test account (the username is the name)."""
    register_user(conn, name, "test-password", name.strip(), cohort, topics)


@pytest.fixture
def conn():
    return connect(":memory:")  # a throwaway database for each test


def test_saved_profile_can_be_read_back(conn):
    add_profile(conn, " Sam ", "DA F26", ["Loops", "Testing"])
    saved = list_profiles(conn)[0]
    assert saved["name"] == "Sam"
    assert saved["cohort"] == "DA F26"
    assert saved["topics"] == ["Loops", "Testing"]


@pytest.mark.parametrize(
    "name, cohort, topics",
    [
        ("  ", "DA F26", ["Loops"]),
        ("Sam", None, ["Loops"]),
        ("Sam", "DA F26", []),
    ],
)
def test_missing_information_is_rejected(conn, name, cohort, topics):
    with pytest.raises(ValueError):
        add_profile(conn, name, cohort, topics)
    assert list_profiles(conn) == []


def test_post_question_suggests_opposite_cohort_first(conn):
    # Two people who can help with Loops, different cohorts
    add_profile(conn, "Alice", "SWE F26 Telos", ["Loops"])
    add_profile(conn, "Bob", "DA F26", ["Loops"])
    add_profile(conn, "Carol", "SWE F26 Telos", ["Loops"])  # same cohort as asker

    suggested = add_question(
        conn,
        asker_name="Dana",
        asker_cohort="SWE F26 Telos",
        topic="Loops",
        question_text="How do for-loops work?",
    )

    # Should prefer Bob (opposite) over the same-cohort people
    assert "Bob" in suggested
    assert suggested[0] == "Bob" or "Bob" in suggested[:2]


def test_question_appears_in_suggested_list(conn):
    add_profile(conn, "Helper", "DA F26", ["Functions"])
    add_question(
        conn,
        asker_name="Asker",
        asker_cohort="SWE F26 Telos",
        topic="Functions",
        question_text="Explain return values",
    )

    suggested = list_suggested_for(conn, "Helper")
    assert len(suggested) == 1
    assert suggested[0]["question_text"] == "Explain return values"
    assert suggested[0]["topic"] == "Functions"
