from analyzer import count_errors


def test_counts_errors_by_type():
    result = count_errors("samples/app.txt")
    assert result == {"TimeoutError": 2, "ValueError": 1}

def test_log_without_errors(tmp_path):
    log = tmp_path / "clean.txt"
    log.write_text("2026-12-21 09:00:01 INFO Service started\n")
    assert count_errors(log) == {}  # your turn

def test_empty_log(tmp_path):
    log = tmp_path / "empty.txt"
    log.write_text("")  # your turn
    assert count_errors(log) == {}  # your turn