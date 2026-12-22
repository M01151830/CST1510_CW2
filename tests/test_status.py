def status_of(open_issues, warning_at=50, limit=100):
    if open_issues >= limit:
        return "OVER LIMIT"
    elif open_issues >= warning_at:
        return "WARNING"
    else:
        return "OK"


def test_status_over_limit():
    assert status_of(150) == "OVER LIMIT"


def test_status_ok():
    assert status_of(20) == "OK"


def test_status_warning():
    assert status_of(60) == "WARNING"


def test_status_warning_boundary():
    assert status_of(50) == "WARNING"