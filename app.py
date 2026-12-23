def hello():
    return "Hello, World!"


def add(a, b):
    return a + b


def multiply(a, b):
    return a * b + a + a + a

def subtract(a, b):
    return a - b
    


if __name__ == "__main__":
    print(hello())
    print("Multiplication:", multiply(5, 10))