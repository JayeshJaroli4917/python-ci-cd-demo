import pytest 
from app.main import func

@pytest.mark.parametrize(
    "a", "b", "want",
    [
        (3,2,6),
        (5,2,10),
        (5,4,20),
    ],
)

def test(a,b,want):
    assert func(a,b)==want