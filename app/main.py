"""Command-line entry point.

The command-line arguments are the untrusted input that reaches each of the
toolkit's vulnerable sinks.
"""

import sys

from app.calc import evaluate
from app.config_store import load_config
from app.database import add_user, connect, get_user_by_username
from app.shell_utils import count_lines


def run(command, value):
    """Dispatch a command with its argument and return the result."""
    if command == "user":
        conn = connect()
        add_user(conn, "alice", "alice@example.com")
        return get_user_by_username(conn, value)
    if command == "lines":
        return count_lines(value)
    if command == "config":
        return load_config(value)
    if command == "calc":
        return evaluate(value)
    raise ValueError("unknown command: %s" % command)


def main():
    command = sys.argv[1]
    value = sys.argv[2]
    print(run(command, value))


if __name__ == "__main__":
    main()
