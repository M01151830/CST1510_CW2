
import pandas as pd

from app_model.ai import ask_ai, build_data_summary
from app_model.db import connect_database
from app_model.records import (
    add_record,
    count_records,
    delete_record,
    search_records,
    update_record,
)
from app_model.schema import create_user_table
from app_model.users import get_user, login_user, register_user


def make_db(tmp_path):
    conn = connect_database(tmp_path / "test.db")
    create_user_table(conn)
    return conn


def make_records(tmp_path):
    conn = make_db(tmp_path)
    pd.DataFrame({
        "name": ["a", "b"],
        "score": [1.0, 2.0]
    }).to_sql("records", conn, index=False)
    return conn


def test_register_then_login(tmp_path):
    conn = make_db(tmp_path)

    ok, message = register_user(conn, "anna", "longenough1")
    assert ok is True

    ok, message = login_user(conn, "anna", "longenough1")
    assert ok is True

    conn.close()


def test_wrong_password_is_refused(tmp_path):
    conn = make_db(tmp_path)

    register_user(conn, "anna", "longenough1")
    ok, message = login_user(conn, "anna", "wrongpassword")

    assert ok is False

    conn.close()


def test_duplicate_username_is_refused(tmp_path):
    conn = make_db(tmp_path)

    register_user(conn, "anna", "longenough1")
    ok, message = register_user(conn, "anna", "anotherpass1")

    assert ok is False

    conn.close()


def test_password_is_not_stored_as_plain_text(tmp_path):
    conn = make_db(tmp_path)

    register_user(conn, "anna", "longenough1")
    user = get_user(conn, "anna")

    assert "longenough1" not in user[2]

    conn.close()


def test_add_update_delete(tmp_path):
    conn = make_records(tmp_path)

    add_record(conn, {"name": "c", "score": 3.0})
    assert count_records(conn) == 3

    update_record(conn, 1, "score", 9.0)
    records = search_records(conn, "name", "a")
    assert records.iloc[0]["score"] == 9.0

    delete_record(conn, 1)
    assert count_records(conn) == 2

    conn.close()


def test_search_finds_a_known_row(tmp_path):
    conn = make_records(tmp_path)

    results = search_records(conn, "name", "a")

    assert len(results) == 1
    assert results.iloc[0]["name"] == "a"

    conn.close()


def test_unknown_column_is_blocked(tmp_path):
    conn = make_records(tmp_path)

    try:
        search_records(conn, "password", "anything")
        assert False
    except ValueError:
        pass

    conn.close()


class FakeResponse:
    class Choice:
        class Message:
            content = "There are 99 repositories."

        message = Message()

    choices = [Choice()]


class FakeCompletions:
    def create(self, **kwargs):
        return FakeResponse()


class FakeChat:
    completions = FakeCompletions()


class FakeClient:
    chat = FakeChat()


def test_summary_mentions_rows_and_columns():
    df = pd.DataFrame({
        "name": ["a", "b"],
        "score": [1, 2]
    })

    summary = build_data_summary(df)

    assert "2 rows" in summary
    assert "name" in summary
    assert "score" in summary


def test_summary_counts_the_categories():
    df = pd.DataFrame({
        "language": ["Python", "Python", "Java"]
    })

    summary = build_data_summary(df)

    assert "Python: 2" in summary
    assert "Java: 1" in summary


def test_ask_ai_sends_the_question_and_returns_the_answer():
    df = pd.DataFrame({"name": ["a", "b"]})

    answer = ask_ai(
        "How many repositories are there?",
        df,
        client=FakeClient()
    )

    assert answer == "There are 99 repositories."


def test_ask_ai_without_a_key_does_not_crash():
    df = pd.DataFrame({"name": ["a", "b"]})

    answer = ask_ai("How many rows?", df)

    assert "No API key found" in answer
