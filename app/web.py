"""A tiny HTTP surface that wires untrusted query parameters into the toolkit.

The request parameters are the untrusted input that reaches each vulnerable
sink below.
"""

from flask import Flask, jsonify, request

from app.calc import evaluate
from app.config_store import load_config, serialize_config
from app.database import add_user, connect, get_user_by_username
from app.shell_utils import count_lines

app = Flask(__name__)

# A demo user store seeded once at startup.
_conn = connect()
add_user(_conn, "alice", "alice@example.com")


@app.route("/user")
def user():
    """Look up a user by the ?username= query parameter."""
    username = request.args.get("username", "")
    row = get_user_by_username(_conn, username)
    return jsonify(found=row is not None, user=row)


@app.route("/lines")
def lines():
    """Count the lines in the file named by the ?path= query parameter."""
    path = request.args.get("path", "")
    return jsonify(lines=count_lines(path))


@app.route("/config")
def config():
    """Decode the config blob supplied in the ?blob= query parameter."""
    blob = request.args.get("blob", "")
    return jsonify(config=load_config(blob))


@app.route("/encode")
def encode():
    """Encode the ?name= query parameter into a config blob (helper endpoint)."""
    return jsonify(blob=serialize_config({"name": request.args.get("name", "")}))


@app.route("/calc")
def calc():
    """Evaluate the arithmetic expression in the ?expr= query parameter."""
    expr = request.args.get("expr", "")
    return jsonify(result=evaluate(expr))
