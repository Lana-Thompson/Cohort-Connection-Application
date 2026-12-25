from datetime import date, datetime, time

import pytest

from src.data_layer import (
    add_study_group,
    connect,
    join_group,
    list_study_groups,
    login_user,
    register_user,
)

NOW = datetime(2027, 1, 1, 12, 0)  # a fixed "now" so results never change


@pytest.fixture
def conn():
    conn = connect(":memory:")
    register_user(conn, "ana", "secret1", "Ana", "DA F26", ["Loops"])
    register_user(conn, "ben", "secret2", "Ben", "SWE F26 Telos", ["Loops"])
    return conn


def make_group(conn, day=date(2027, 1, 2), location="Library"):
    ana = login_user(conn, "ana", "secret1")["id"]
    add_study_group(conn, ana, "Loops", day, time(15, 0), location, now=NOW)


def test_joining_twice_lists_a_person_once(conn):
    make_group(conn)
    group_id = list_study_groups(conn, now=NOW)[0]["id"]
    ben = login_user(conn, "ben", "secret2")["id"]
    join_group(conn, group_id, ben)
    join_group(conn, group_id, ben)
    assert list_study_groups(conn, now=NOW)[0]["members"] == [
        "Ana (DA F26)",
        "Ben (SWE F26 Telos)",
    ]


@pytest.mark.parametrize(
    "day, location",
    [
        (date(2026, 12, 31), "Library"),  # in the past
        (date(2027, 1, 2), "   "),  # no location
    ],
)
def test_bad_group_is_rejected(conn, day, location):
    with pytest.raises(ValueError):
        make_group(conn, day, location)
    assert list_study_groups(conn, now=NOW) == []


def test_finished_groups_are_hidden(conn):
    make_group(conn)
    assert list_study_groups(conn, now=datetime(2027, 1, 3)) == []
