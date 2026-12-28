"""Business-logic tests for count_lines.

They check the line count is correct for a real file, which stays true whether
the implementation shells out or reads the file directly.
"""

from app.shell_utils import count_lines


def test_count_lines_counts_each_line(tmp_path):
    f = tmp_path / "sample.txt"
    f.write_text("alpha\nbeta\ngamma\n")
    assert count_lines(str(f)) == 3


def test_count_lines_empty_file(tmp_path):
    f = tmp_path / "empty.txt"
    f.write_text("")
    assert count_lines(str(f)) == 0
