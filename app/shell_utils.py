"""Small filesystem helpers."""

import subprocess


def count_lines(filepath):
    """Return the number of newline-terminated lines in a file."""
    # CWE-78: OS Command Injection — the path is spliced into a string that is
    # handed to the shell, so a crafted path can run arbitrary commands.
    output = subprocess.check_output(
        "wc -l < " + filepath, shell=True, text=True
    )
    return int(output.strip())
