from app import greet


def test_greet():
    assert greet("Krishna") == "Hello, Krishna! Welcome to the DevOps world."


def test_greet_with_another_name():
    assert greet("Alex") == "Hello, Alex! Welcome to the DevOps world."