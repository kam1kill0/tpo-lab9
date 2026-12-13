import pytest

from calculator import Calculator


@pytest.mark.parametrize(
    "left, right, expected",
    [
        pytest.param(2, 3, 5, id="positive"),
        pytest.param(-2, -3, -5, id="negative"),
        pytest.param(-7, 7, 0, id="opposite-signs"),
        pytest.param(0, 9, 9, id="left-zero"),
        pytest.param(9, 0, 9, id="right-zero"),
        pytest.param(1.25, 2.5, 3.75, id="fractions"),
    ],
)
def test_add(left, right, expected):
    assert Calculator.add(left, right) == expected


@pytest.mark.parametrize(
    "dividend, divisor, expected",
    [
        pytest.param(8, 2, 4.0, id="exact"),
        pytest.param(7, 2, 3.5, id="fraction"),
        pytest.param(-8, 2, -4.0, id="negative-dividend"),
        pytest.param(8, -2, -4.0, id="negative-divisor"),
        pytest.param(-8, -2, 4.0, id="both-negative"),
        pytest.param(0, 5, 0.0, id="zero-dividend"),
        pytest.param(1, 3, 0.3333333333333333, id="one-third"),
    ],
)
def test_divide(dividend, divisor, expected):
    assert Calculator.divide(dividend, divisor) == pytest.approx(expected)


@pytest.mark.parametrize(
    "dividend, divisor",
    [
        pytest.param(5, 0, id="integer-zero"),
        pytest.param(0, 0, id="zero-by-zero"),
        pytest.param(-5, 0.0, id="float-zero"),
        pytest.param(5, -0.0, id="negative-float-zero"),
    ],
)
def test_divide_by_zero(dividend, divisor):
    with pytest.raises(ZeroDivisionError):
        Calculator.divide(dividend, divisor)


@pytest.mark.parametrize(
    "number, expected",
    [
        pytest.param(-7, False, id="negative"),
        pytest.param(0, False, id="zero"),
        pytest.param(1, False, id="one"),
        pytest.param(2, True, id="smallest-prime"),
        pytest.param(3, True, id="odd-prime"),
        pytest.param(4, False, id="even-composite"),
        pytest.param(9, False, id="square-of-three"),
        pytest.param(15, False, id="odd-composite"),
        pytest.param(25, False, id="square-of-five"),
        pytest.param(97, True, id="two-digit-prime"),
        pytest.param(121, False, id="square-of-eleven"),
    ],
)
def test_is_prime_number(number, expected):
    assert Calculator.is_prime_number(number) is expected
