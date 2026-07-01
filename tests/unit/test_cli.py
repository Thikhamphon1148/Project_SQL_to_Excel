from unittest.mock import patch
from my_project.cli import ask_table

@patch("builtins.input", return_value="1")
def test_ask_table(mock_input):
    result = ask_table(["users"])
    assert result == "users"

@patch("builtins.input", side_effect=["9", "1"])
def test_ask_table_retries_on_invalid_input(mock_input):
    result = ask_table(["users"])
    assert result == "users"

@patch("builtins.input", side_effect=["abc", "1"])
def test_ask_table_retries_on_numeric_input(mock_input):
    result = ask_table(["users"])
    assert result == "users"