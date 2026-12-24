"""Everything that reads or writes the database."""

import sqlite3

DB_PATH = "cohort.db"  # .gitignore already ignores *.db files


def connect(path=DB_PATH):
    """Open the database and create the profiles table if it isn't there."""
    conn = sqlite3.connect(path)
    conn.execute("""
        CREATE TABLE IF NOT EXISTS profiles (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            cohort TEXT NOT NULL,
            topics TEXT NOT NULL,
            interests TEXT NOT NULL,
            UNIQUE (name, cohort)
        )
    """)
    return conn


def add_profile(conn, name, cohort, topics, interests=""):
    """Save a profile. Raises ValueError with a message the user can read."""
    name = " ".join(name.split())  # removes extra spaces
    if not name or not cohort:
        raise ValueError("Enter your name and choose your cohort.")
    if not topics:
        raise ValueError("Pick at least one topic you can help with.")
    # The ? marks keep what people type from being run as database commands.
    duplicate = conn.execute(
        "SELECT 1 FROM profiles WHERE lower(name) = lower(?) AND cohort = ?",
        (name, cohort),
    ).fetchone()
    if duplicate:
        raise ValueError("That name already has a profile in this cohort.")
    with conn:  # saves the change
        conn.execute(
            "INSERT INTO profiles (name, cohort, topics, interests) "
            "VALUES (?, ?, ?, ?)",
            (name, cohort, ",".join(topics), interests.strip()),
        )


def list_profiles(conn):
    """Return every profile as a dictionary, sorted by name."""
    rows = conn.execute(
        "SELECT name, cohort, topics, interests FROM profiles ORDER BY name"
    )
    return [
        {"name": n, "cohort": c, "topics": s.split(","), "interests": i}
        for n, c, s, i in rows
    ]
