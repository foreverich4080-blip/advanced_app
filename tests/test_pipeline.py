import pytest

from pipeline import validate_topic

def test_validate_topic():
    assert validate_topic("AI automation") == "AI automation" # it means i expect them to be equal.

def test_validate_topic_strips_spaces():
    assert validate_topic(" AI automation ") == "AI automation"


def test_validate_topic_rejects_empty():
    try:
        validate_topic("")
        assert False # I expect my function to reject an empty topic

    except ValueError:
        assert True # Then ity should raise a value error after that.



def test_validate_topic_rejects_short_topic():
    try:
        validate_topic("AI")
        assert False

    except ValueError:
        assert True


















































