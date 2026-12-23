from app import hello, add


def test_hello():
    assert hello() == "Hello, World!"


def test_add():
    assert add(10, 20) == 30


def test_add_negative_numbers():
    assert add(-5, -5) == -10