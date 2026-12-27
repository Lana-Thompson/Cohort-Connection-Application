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


def _find_helpers(conn, topic, asker_id, asker_cohort, limit=3):
    """IDs of others who list the topic, other cohorts first."""
    rows = conn.execute(
        "SELECT id, cohort, topics FROM users WHERE id != ?", (asker_id,)
    ).fetchall()
    helpers = [r for r in rows if topic in r[2].split(",")]
    helpers.sort(key=lambda r: r[1] == asker_cohort)  # other cohorts sort first
    return [r[0] for r in helpers[:limit]]


def _names(conn, ids):
    """Turn a saved string like "2,5" into display names."""
    return [
        conn.execute("SELECT name FROM users WHERE id = ?", (i,)).fetchone()[0]
        for i in ids.split(",")
        if i
    ]


def add_question(conn, asker_id, topic, question_text):
    """Post a question and suggest up to 3 helpers. Returns their names."""
    asker = conn.execute(
        "SELECT name, cohort FROM users WHERE id = ?", (asker_id,)
    ).fetchone()
    if not asker or not topic or not question_text.strip():
        raise ValueError("Choose a topic and write your question.")
    name, cohort = asker
    helpers = _find_helpers(conn, topic, asker_id, cohort)
    suggested = ",".join(str(i) for i in helpers)
    with conn:
        conn.execute(
            """INSERT INTO questions
               (asker_name, asker_cohort, topic, question_text, status, suggested_to)
               VALUES (?, ?, ?, ?, 'open', ?)""",
            (name, cohort, topic, question_text.strip(), suggested),
        )
    return _names(conn, suggested)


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
            "suggested_to": _names(conn, r[6] or ""),
            "accepted_by": r[7],
            "response": r[8],
        }
        for r in rows
    ]


def list_suggested_for(conn, user_id):
    """Open questions that were suggested to this account."""
    rows = conn.execute(
        "SELECT id, asker_name, asker_cohort, topic, question_text, suggested_to "
        "FROM questions WHERE status = 'open'"
    )
    return [
        {
            "id": r[0],
            "asker_name": r[1],
            "asker_cohort": r[2],
            "topic": r[3],
            "question_text": r[4],
        }
        for r in rows
        if str(user_id) in (r[5] or "").split(",")
    ]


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


INTEREST_CATEGORIES = {
    "Creative Hobbies": [
        "Painting",
        "Drawing",
        "Photography",
        "Journaling",
        "Scrapbooking",
        "Sewing",
        "Knitting",
        "Crocheting",
        "Pottery",
        "DIY Projects",
        "Jewelry Making",
        "Candle Making",
        "Makeup",
        "Nail Art",
        "Writing",
    ],
    "Music & Entertainment": [
        "Listening to Music",
        "Singing",
        "Playing Instruments",
        "Concerts",
        "Music Production",
        "Dancing",
        "Watching Movies",
        "Watching TV Shows",
        "Anime",
        "Reading",
        "Podcasts",
    ],
    "Sports & Activities": [
        "Basketball",
        "Football",
        "Soccer",
        "Volleyball",
        "Tennis",
        "Swimming",
        "Running",
        "Yoga",
        "Pilates",
        "Gym",
        "Hiking",
        "Biking",
        "Skating",
        "Bowling",
        "Golf",
    ],
    "Food & Lifestyle": [
        "Cooking",
        "Baking",
        "Coffee Shops",
        "Food Exploring",
        "Traveling",
        "Shopping",
        "Thrifting",
        "Fashion",
        "Interior Decorating",
        "Gardening",
    ],
    "Games & Social": [
        "Video Games",
        "Board Games",
        "Card Games",
        "Puzzles",
        "Trivia",
        "Game Nights",
    ],
    "Outdoors & Adventure": [
        "Camping",
        "Fishing",
        "Beach Trips",
        "Nature Walks",
        "Kayaking",
        "Rock Climbing",
        "Road Trips",
        "Stargazing",
        "Picnics",
    ],
}


def joined_categories(conn, user_id):
    """Boards a fellow belongs to: any category they picked an interest in."""
    saved = (
        conn.execute("SELECT interests FROM users WHERE id = ?", (user_id,))
        .fetchone()[0]
        .split(",")
    )
    return [
        c for c, options in INTEREST_CATEGORIES.items() if set(options) & set(saved)
    ]


def save_interests(conn, user_id, interests):
    with conn:
        conn.execute(
            "UPDATE users SET interests = ? WHERE id = ?",
            (",".join(interests), user_id),
        )


def _create_posts_table(conn):
    conn.execute(
        "CREATE TABLE IF NOT EXISTS board_posts "
        "(id INTEGER PRIMARY KEY, category TEXT, user_id INTEGER, "
        "message TEXT, posted_at TEXT)"
    )


def add_post(conn, user_id, category, message, now=None):
    """Save a message on a category board."""
    _create_posts_table(conn)
    if category not in joined_categories(conn, user_id):
        raise ValueError("Pick an interest in this category to join its board.")
    message = message.strip()
    if not message:
        raise ValueError("Write something before posting.")
    posted_at = (now or datetime.now()).isoformat()
    with conn:
        conn.execute(
            "INSERT INTO board_posts (category, user_id, message, posted_at) "
            "VALUES (?, ?, ?, ?)",
            (category, user_id, message, posted_at),
        )


def list_posts(conn, category, limit=50):
    """The newest posts on one board, newest first."""
    _create_posts_table(conn)
    rows = conn.execute(
        "SELECT users.name, users.cohort, message, posted_at, board_posts.id "
        "FROM board_posts "
        "JOIN users ON users.id = board_posts.user_id "
        "WHERE category = ? ORDER BY posted_at DESC LIMIT ?",
        (category, limit),
    )
    return [
        {
            "name": r[0],
            "cohort": r[1],
            "message": r[2],
            "posted_at": datetime.fromisoformat(r[3]),
            "id": r[4],
        }
        for r in rows
    ]


REACTIONS = ["❤️", "😂", "🙋 Me too"]


def _create_activity_tables(conn):
    conn.execute(
        "CREATE TABLE IF NOT EXISTS replies "
        "(id INTEGER PRIMARY KEY, post_id INTEGER, user_id INTEGER, message TEXT)"
    )
    conn.execute(
        "CREATE TABLE IF NOT EXISTS reactions "
        "(post_id INTEGER, user_id INTEGER, emoji TEXT, "
        "UNIQUE (post_id, user_id, emoji))"
    )


def _check_member(conn, user_id, post_id):
    """Only members of a post's board may reply or react."""
    _create_posts_table(conn)
    _create_activity_tables(conn)
    row = conn.execute(
        "SELECT category FROM board_posts WHERE id = ?", (post_id,)
    ).fetchone()
    if not row or row[0] not in joined_categories(conn, user_id):
        raise ValueError("Join this board first.")


def add_reply(conn, user_id, post_id, message):
    _check_member(conn, user_id, post_id)
    message = message.strip()
    if not message:
        raise ValueError("Write something before replying.")
    with conn:
        conn.execute(
            "INSERT INTO replies (post_id, user_id, message) VALUES (?, ?, ?)",
            (post_id, user_id, message),
        )


def list_replies(conn, post_id):
    """Replies to one post, oldest first."""
    _create_activity_tables(conn)
    rows = conn.execute(
        "SELECT users.name, message FROM replies "
        "JOIN users ON users.id = replies.user_id "
        "WHERE post_id = ? ORDER BY replies.id",
        (post_id,),
    )
    return [{"name": r[0], "message": r[1]} for r in rows]


def toggle_reaction(conn, user_id, post_id, emoji):
    """Add a reaction, or remove it if this fellow already gave it."""
    _check_member(conn, user_id, post_id)
    with conn:
        removed = conn.execute(
            "DELETE FROM reactions WHERE post_id = ? AND user_id = ? AND emoji = ?",
            (post_id, user_id, emoji),
        ).rowcount
        if not removed:
            conn.execute(
                "INSERT INTO reactions VALUES (?, ?, ?)", (post_id, user_id, emoji)
            )


def count_reactions(conn, post_id):
    _create_activity_tables(conn)
    rows = conn.execute(
        "SELECT emoji, COUNT(*) FROM reactions WHERE post_id = ? GROUP BY emoji",
        (post_id,),
    )
    return dict(rows.fetchall())


def _create_chat_table(conn):
    conn.execute(
        "CREATE TABLE IF NOT EXISTS chat_messages "
        "(id INTEGER PRIMARY KEY, category TEXT, user_id INTEGER, message TEXT)"
    )


def add_message(conn, user_id, category, message):
    """Send a chat message to a room the fellow belongs to."""
    _create_chat_table(conn)
    if category not in joined_categories(conn, user_id):
        raise ValueError("Join this room first.")
    if not message.strip():
        return
    with conn:
        conn.execute(
            "INSERT INTO chat_messages (category, user_id, message) VALUES (?, ?, ?)",
            (category, user_id, message.strip()),
        )


def list_messages(conn, category, limit=50):
    """The latest messages in a room, oldest first."""
    _create_chat_table(conn)
    rows = conn.execute(
        "SELECT users.name, users.cohort, message FROM chat_messages "
        "JOIN users ON users.id = chat_messages.user_id "
        "WHERE category = ? ORDER BY chat_messages.id DESC LIMIT ?",
        (category, limit),
    ).fetchall()
    return [{"name": r[0], "cohort": r[1], "message": r[2]} for r in reversed(rows)]
