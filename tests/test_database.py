"""Business-logic tests for the user store.

These assert what the functions are *for* (storing and finding users), not how
they build their SQL, so a parameterized-query fix keeps them green.
"""

from app.database import add_user, connect, get_user_by_username, init_db


def test_init_db_is_idempotent():
    conn = connect()
    # Calling init_db again on an existing schema must not raise.
    init_db(conn)
    assert conn.execute("SELECT COUNT(*) FROM users").fetchone()[0] == 0


def test_add_user_returns_incrementing_ids():
    conn = connect()
    first = add_user(conn, "alice", "alice@example.com")
    second = add_user(conn, "bob", "bob@example.com")
    assert first == 1
    assert second == 2


def test_get_user_by_username_returns_matching_row():
    conn = connect()
    add_user(conn, "alice", "alice@example.com")
    add_user(conn, "bob", "bob@example.com")

    row = get_user_by_username(conn, "bob")
    assert row is not None
    _id, username, email = row
    assert username == "bob"
    assert email == "bob@example.com"


def test_get_user_by_username_unknown_returns_none():
    conn = connect()
    add_user(conn, "alice", "alice@example.com")
    assert get_user_by_username(conn, "nobody") is None
