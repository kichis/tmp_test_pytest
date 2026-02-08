import pytest

def test_greet():
    from func import greet
    assert greet(None) == 'Hello, guest!'
    assert greet('Jane') == 'Hello, Jane!'

def test_devide():
    from func import devide
    assert devide(10, 2) == 5
    assert devide(-6, 3) == -2
    with pytest.raises(ZeroDivisionError, match="zero!"):
        devide(5, 0)



@pytest.mark.parametrize("a, b, expected", [
    (10, 2, 5),
    (-6, 3, -2),
])
def test_devide_decorated(a, b, expected):
    from func import devide
    assert devide(a, b) == expected