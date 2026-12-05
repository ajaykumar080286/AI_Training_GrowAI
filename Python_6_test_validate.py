from prompt_service import prompt_validate
import pytest

def test_valid_prompt():
    assert prompt_validate("Hello AI") == "good to go"

def test_empty_prompt():
    try:
        prompt_validate("")
    except ValueError as e:
        assert str(e) == "Prompt cannot be empty."
def test_empty_prompt():
    with pytest.raises(ValueError, match="Prompt cannot be empty."):
        prompt_validate("")


def test_too_long_prompt():
    with pytest.raises(ValueError, match="Prompt is too long. Maximum length is 1000 characters."):
        prompt_validate("A" * 1001)


def test_prompt_too_long():
    long_prompt = "a" * 1001

    with pytest.raises(
        ValueError,
        match="Prompt is too long. Maximum length is 1000 characters."
    ):
        prompt_validate(long_prompt)
