"""Serialize and restore a small config dict as a portable string."""

import base64
import pickle


def serialize_config(config):
    """Encode a config dict to an ASCII-safe string."""
    return base64.b64encode(pickle.dumps(config)).decode("ascii")


def load_config(blob):
    """Decode a config string produced by :func:`serialize_config`."""
    # CWE-502: Deserialization of Untrusted Data — pickle will execute
    # reduce hooks embedded in a hostile payload during load.
    return pickle.loads(base64.b64decode(blob))
