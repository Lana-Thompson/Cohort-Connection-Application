"""Everything that reads or writes the database."""

import hashlib
import secrets
import sqlite3
from datetime import datetime

DB_PATH = "cohort.db"


def connect(path=DB_PATH):
    """Open the database and create tables if they aren't there."""
    conn = sqlite3.connect(path)
    conn.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY,
            username TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL,
            salt TEXT NOT NULL,
            name TEXT NOT NULL,
            cohort TEXT NOT NULL,
            topics TEXT NOT NULL,
            interests TEXT NOT NULL
        )
    """)
    conn.execute("""
        CREATE TABLE IF NOT EXISTS questions (
            id INTEGER PRIMARY KEY,
            asker_name TEXT NOT NULL,
            asker_cohort TEXT NOT NULL,
            topic TEXT NOT NULL,
            question_text TEXT NOT NULL,
            status TEXT NOT NULL DEFAULT 'open',
            suggested_to TEXT,
            accepted_by TEXT,
            response TEXT
        )
    """)
    conn.execute("""
        CREATE TABLE IF NOT EXISTS study_groups (
            id INTEGER PRIMARY KEY,
            topic TEXT NOT NULL,
            starts_at TEXT NOT NULL,
            location TEXT NOT NULL
        )
    """)
    conn.execute("""
        CREATE TABLE IF NOT EXISTS group_members (
            group_id INTEGER NOT NULL,
            user_id INTEGER NOT NULL,
            UNIQUE (group_id, user_id)
        )
    """)
    return conn


def _hash_password(password: str, salt: str) -> str:
    return hashlib.sha256((salt + password).encode()).hexdigest()


def register_user(conn, username, password, name, cohort, topics, interests=""):
    """Create a new account with a profile."""
    username = username.strip().lower()
    if not username or not password or not name or not cohort or not topics:
        raise ValueError(
            "Username, password, name, cohort, and at least one topic are required."
        )
    if len(password) < 6:
        raise ValueError("Password must be at least 6 characters.")

    existing = conn.execute(
        "SELECT 1 FROM users WHERE username = ?", (username,)
    ).fetchone()
    if existing:
        raise ValueError("That username is already taken.")

    salt = secrets.token_hex(16)
    password_hash = _hash_password(password, salt)

    with conn:
        conn.execute(
            """INSERT INTO users
               (username, password_hash, salt, name, cohort, topics, interests)
               VALUES (?, ?, ?, ?, ?, ?, ?)""",
            (
                username,
                password_hash,
                salt,
                name.strip(),
                cohort,
                ",".join(topics),
                interests.strip(),
            ),
        )


def login_user(conn, username, password):
    """Return user dict if credentials are valid, otherwise raise ValueError."""
    username = username.strip().lower()
    row = conn.execute(
        "SELECT id, password_hash, salt, name, cohort, topics, interests FROM users WHERE username = ?",
        (username,),
    ).fetchone()
    if not row:
        raise ValueError("Invalid username or password.")

    user_id, stored_hash, salt, name, cohort, topics, interests = row
    if _hash_password(password, salt) != stored_hash:
        raise ValueError("Invalid username or password.")

    return {
        "id": user_id,
        "username": username,
        "name": name,
        "cohort": cohort,
        "topics": topics.split(","),
        "interests": interests,
    }


def list_profiles(conn):
    """Return every profile as a dictionary, sorted by name."""
    rows = conn.execute(
        "SELECT name, cohort, topics, interests FROM users ORDER BY name"
    )
    return [
        {"name": n, "cohort": c, "topics": s.split(","), "interests": i}
        for n, c, s, i in rows
    ]


def _get_opposite_cohort_people(conn, topic, asker_cohort, limit=3):
    """Find people who can help with the topic, preferring opposite cohorts."""
    rows = conn.execute("SELECT name, cohort, topics FROM users").fetchall()

    opposite = []
    same = []
    for name, cohort, topics_str in rows:
        if topic in topics_str.split(","):
            if cohort != asker_cohort:
                opposite.append(name)
            else:
                same.append(name)

    suggested = opposite[:limit]
    if len(suggested) < limit:
        suggested.extend(same[: limit - len(suggested)])
    return suggested[:limit]


def add_question(conn, asker_name, asker_cohort, topic, question_text):
    """Post a question and automatically suggest 2–3 helpers."""
    if not asker_name or not asker_cohort or not topic or not question_text.strip():
        raise ValueError("Fill in your name, cohort, topic, and question.")

    suggested = _get_opposite_cohort_people(conn, topic, asker_cohort, limit=3)
    suggested_str = ",".join(suggested) if suggested else ""

    with conn:
        conn.execute(
            """INSERT INTO questions
               (asker_name, asker_cohort, topic, question_text, status, suggested_to)
               VALUES (?, ?, ?, ?, 'open', ?)""",
            (
                asker_name.strip(),
                asker_cohort,
                topic,
                question_text.strip(),
                suggested_str,
            ),
        )
    return suggested


def list_questions(conn, status=None):
    """Return questions, optionally filtered by status."""
    if status:
        rows = conn.execute(
            "SELECT id, asker_name, asker_cohort, topic, question_text, status, "
            "suggested_to, accepted_by, response "
            "FROM questions WHERE status = ? ORDER BY id DESC",
            (status,),
        )
    else:
        rows = conn.execute(
            "SELECT id, asker_name, asker_cohort, topic, question_text, status, "
            "suggested_to, accepted_by, response "
            "FROM questions ORDER BY id DESC"
        )
    return [
        {
            "id": r[0],
            "asker_name": r[1],
            "asker_cohort": r[2],
            "topic": r[3],
            "question_text": r[4],
            "status": r[5],
            "suggested_to": r[6].split(",") if r[6] else [],
            "accepted_by": r[7],
            "response": r[8],
        }
        for r in rows
    ]


def list_suggested_for(conn, name):
    """Questions that were suggested to this person and are still open."""
    rows = conn.execute(
        "SELECT id, asker_name, asker_cohort, topic, question_text, suggested_to "
        "FROM questions WHERE status = 'open' AND suggested_to LIKE ?",
        (f"%{name}%",),
    )
    results = []
    for r in rows:
        suggested = r[5].split(",") if r[5] else []
        if name in suggested:
            results.append(
                {
                    "id": r[0],
                    "asker_name": r[1],
                    "asker_cohort": r[2],
                    "topic": r[3],
                    "question_text": r[4],
                }
            )
    return results


def accept_and_solve(conn, question_id, responder_name, response):
    """Mark a question as solved with the given response."""
    if not response.strip():
        raise ValueError("Write a response before submitting.")
    with conn:
        conn.execute(
            """UPDATE questions
               SET status = 'solved', accepted_by = ?, response = ?
               WHERE id = ? AND status = 'open'""",
            (responder_name.strip(), response.strip(), question_id),
        )


def add_study_group(conn, user_id, topic, day, time, location, now=None):
    """Save a study group and add the person who made it as a member."""
    location = location.strip()
    if not (user_id and topic and day and time and location):
        raise ValueError("Fill in every field.")
    starts_at = datetime.combine(day, time)
    if starts_at <= (now or datetime.now()):
        raise ValueError("Pick a date and time in the future.")
    with conn:
        cursor = conn.execute(
            "INSERT INTO study_groups (topic, starts_at, location) VALUES (?, ?, ?)",
            (topic, starts_at.isoformat(), location),
        )
        join_group(conn, cursor.lastrowid, user_id)


def join_group(conn, group_id, user_id):
    """Add a fellow to a group. Joining twice changes nothing."""
    with conn:
        conn.execute(
            "INSERT OR IGNORE INTO group_members (group_id, user_id) VALUES (?, ?)",
            (group_id, user_id),
        )


def list_study_groups(conn, now=None):
    """Return upcoming groups, soonest first, with who has joined."""
    rows = conn.execute(
        "SELECT id, topic, starts_at, location FROM study_groups "
        "WHERE starts_at > ? ORDER BY starts_at",
        ((now or datetime.now()).isoformat(),),
    ).fetchall()
    groups = []
    for group_id, topic, starts_at, location in rows:
        members = conn.execute(
            "SELECT users.id, name, cohort FROM group_members "
            "JOIN users ON users.id = group_members.user_id "
            "WHERE group_id = ? ORDER BY name",
            (group_id,),
        ).fetchall()
        groups.append(
            {
                "id": group_id,
                "topic": topic,
                "starts_at": datetime.fromisoformat(starts_at),
                "location": location,
                "member_ids": [m[0] for m in members],
                "members": [f"{m[1]} ({m[2]})" for m in members],
            }
        )
    return groups
