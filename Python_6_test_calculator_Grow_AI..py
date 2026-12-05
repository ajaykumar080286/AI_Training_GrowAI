from calculator import add, substract

def test_add_positive():
    assert add(2, 3) == 5

def test_substract_positive():
    assert substract(5, 3) == 2
