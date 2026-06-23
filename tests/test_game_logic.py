import os
import sys

sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from logic_utils import get_range_for_difficulty, parse_guess, check_guess, update_score


def test_get_range_for_difficulty_easy():
    assert get_range_for_difficulty("Easy") == (1, 20)


def test_parse_guess_valid_integer():
    ok, guess, err = parse_guess("42")
    assert ok is True
    assert guess == 42
    assert err is None


def test_parse_guess_invalid_text():
    ok, guess, err = parse_guess("hello")
    assert ok is False
    assert guess is None
    assert err == "That is not a number."


def test_check_guess_too_high():
    outcome, message = check_guess(60, 50)
    assert outcome == "Too High"
    assert "LOWER" in message


def test_check_guess_too_low():
    outcome, message = check_guess(40, 50)
    assert outcome == "Too Low"
    assert "HIGHER" in message


def test_check_guess_win():
    outcome, message = check_guess(50, 50)
    assert outcome == "Win"
    assert "Correct" in message


def test_update_score_on_win():
    score = update_score(0, "Win", 1)
    assert score > 0