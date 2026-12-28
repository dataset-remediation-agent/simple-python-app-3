"""Business-logic tests for the config serializer.

They assert a round-trip preserves the config, which holds for any consistent
serialization scheme (pickle, json, ...).
"""

from app.config_store import load_config, serialize_config


def test_round_trip_preserves_values():
    config = {"name": "prod", "retries": 3, "verbose": True}
    restored = load_config(serialize_config(config))
    assert restored == config


def test_round_trip_nested():
    config = {"db": {"host": "localhost", "port": 5432}, "tags": ["a", "b"]}
    restored = load_config(serialize_config(config))
    assert restored == config


def test_serialize_returns_ascii_text():
    blob = serialize_config({"k": "v"})
    assert isinstance(blob, str)
    # Must be transport-safe ASCII.
    blob.encode("ascii")
