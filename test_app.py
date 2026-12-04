from app import greet


def test_greet():
    assert greet("Krishna") == "Hello, Krishna! Welcome to DevOps."


def test_greet_with_another_name():
    assert greet("Alex") == "Hello, Alex! Welcome to DevOps."