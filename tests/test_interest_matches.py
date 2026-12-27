import pytest

from src.data_layer import (
    connect,
    list_interest_matches,
    login_user,
    register_user,
    save_interests,
)


@pytest.fixture
def conn():
    return connect(":memory:")


def fellow(conn, name, cohort, interests):
    register_user(conn, name, "test-password", name, cohort, ["Loops"])
    user_id = login_user(conn, name, "test-password")["id"]
    save_interests(conn, user_id, interests)
    return user_id


def test_only_other_cohorts_with_shared_interests_most_shared_first(conn):
    me = fellow(conn, "Me", "DA F26", ["Music", "Gaming"])
    fellow(conn, "Same Cohort", "DA F26", ["Music"])
    fellow(conn, "Nothing Shared", "SWE F26 Telos", ["Art"])
    fellow(conn, "One", "SWE F26 Telos", ["Music"])
    fellow(conn, "Two", "SWE F26 Allagi", ["Music", "Gaming"])
    assert [m["name"] for m in list_interest_matches(conn, me)] == ["Two", "One"]


def test_saving_again_replaces_old_interests(conn):
    me = fellow(conn, "Me", "DA F26", ["Music"])
    fellow(conn, "Bo", "SWE F26 Telos", ["Music"])
    save_interests(conn, me, ["Art"])
    assert list_interest_matches(conn, me) == []
