from app import hello, add, multiply


def test_hello():
    assert hello() == "Hello, World!"


def test_add():
    assert add(10, 20) == 30


def test_add_negative_numbers():
    assert add(-5, -5) == -10


def test_multiply():
    assert multiply(5, 10) == 50

def test_subtract():
    assert subtract(10, 5) == 5