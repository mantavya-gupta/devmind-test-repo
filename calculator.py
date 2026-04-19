# Calculator functions
def add(a, b):
    """Return the sum of a and b"""
    return a + b

def subtract(a, b):
    """Return the difference of a and b"""
    return a - b

def multiply(a, b):
    """Return the product of a and b"""
    return a * b

if __name__ == "__main__":
    print("Calculator demo:")
    print("2 + 2 =", add(2, 2))
    print("5 - 3 =", subtract(5, 3))
    print("4 * 5 =", multiply(4, 5))