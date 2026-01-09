"""
TESZTELENDŐ FELADAT - NumberValidator osztály unit tesztek

A feladat: Írj unit teszteket a NumberValidator osztály metódusaihoz!
Használd a különböző assert típusokat!
"""

import number_validator
from number_validator import NumberValidator


# ============================================================================
# FELADAT: Írd meg az alábbi teszteket!
# ============================================================================

#python -m pytest test_number_validator.py -v

def test_is_even_equal():
    """1.1 Assert equal - páros szám ellenőrzés"""
    # TODO: Hozz létre egy NumberValidator példányt
    validator = NumberValidator()
    # TODO: Hívd meg az is_even metódust páros számmal
    result = validator.is_even(2)
    # TODO: Ellenőrizd, hogy az eredmény True
    assert result == True


def test_is_even_not_equal():
    """1.2 Assert not equal - páratlan szám ellenőrzés"""
    # TODO: Hozz létre egy NumberValidator példányt
    validator = NumberValidator()
    # TODO: Hívd meg az is_even metódust páratlan számmal
    result = validator.is_even(3)
    # TODO: Ellenőrizd, hogy az eredmény NEM egyenlő True-val
    assert result != True

    pass


def test_is_even_with_zero():
    """1.3 Speciális eset - nulla kezelése"""
    # TODO: Hozz létre egy NumberValidator példányt
    validator = NumberValidator()
    # TODO: Hívd meg az is_even metódust 0-val
    result = validator.is_even(0)
    # TODO: Ellenőrizd, hogy az eredmény True-e?
    assert result == True


def test_is_positive_greater_than():
    """2.1 Assert > - pozitív szám ellenőrzés"""
    # TODO: Hozz létre egy NumberValidator példányt
    validator = NumberValidator()
    # TODO: Hívd meg az is_positive metódust pozitív számmal
    result = validator.is_positive(1)
    # TODO: Ellenőrizd, hogy az eredmény True-e?

    assert result == True


def test_is_positive_with_negative():
    """2.2 Negatív szám ellenőrzés"""
    # TODO: Hozz létre egy NumberValidator példányt
    validator = NumberValidator()
    # TODO: Hívd meg az is_positive metódust pozitív számmal
    result_positive = validator.is_positive(1)
    # TODO: Hívd meg az is_positive metódust negatív számmal
    result_negative = validator.is_positive(-2)
    # TODO: Ellenőrizd, hogy az eredmény True vagy False?
    assert result_positive == True

    assert result_negative == False



def test_is_in_range_less_than():
    """3.1 Assert <, <= - tartományon belüli ellenőrzés"""
    # TODO: Hozz létre egy NumberValidator példányt
    validator = NumberValidator()
    # TODO: Hívd meg az is_in_range metódust egy számmal, ami a tartományban van
    result = validator.is_in_range(4, 2, 20)
    # TODO: Ellenőrizd, hogy az eredmény True
    assert result is True


def test_is_in_range_out_of_range():
    """3.2 Assert <, <= - tartományon kívüli ellenőrzés"""
    # TODO: Hozz létre egy NumberValidator példányt
    validator = NumberValidator()
    # TODO: Hívd meg az is_in_range metódust egy számmal, ami a tartományon kívül van
    result = validator.is_in_range(2, 4, 20)
    # TODO: Ellenőrizd, hogy az eredmény False
    assert result is False


def test_get_absolute_value_isinstance():
    """4. Assert isinstance - típus ellenőrzés"""
    # TODO: Hozz létre egy NumberValidator példányt
    validator = NumberValidator()
    # TODO: Hívd meg a get_absolute_value metódust negatív számmal (pl. -5)
    result = validator.get_absolute_value(-5)
    # TODO: Ellenőrizd, hogy az eredmény integer típusú
    assert isinstance(result, int)
    # TODO: Ellenőrizd, hogy az eredmény NEM string típusú
    assert not isinstance(result, str)


def test_is_divisible_by_true_false():
    """5. Assert True/False - oszthatóság ellenőrzés"""
    # TODO: Hozz létre egy NumberValidator példányt
    validator = NumberValidator()   
    # TODO: Hívd meg az is_divisible_by metódust olyan számmal, ami osztható egymással
    result = validator.is_divisible_by(4, 2)
    # TODO: Ellenőrizd, hogy az eredmény True
    assert result == True
    # TODO: Hívd meg olyan számmal, ami NEM osztható (maradékos osztás)
    result = validator.is_divisible_by(3, 2)
    # TODO: Ellenőrizd, hogy az eredmény False
    assert result is False


def test_square_none():
    """6. Assert None - None ellenőrzés"""
    # TODO: Hozz létre egy NumberValidator példányt
    validator = NumberValidator()
    # TODO: Hívd meg a square metódust None értékkel
    result = validator.square(None)
    # TODO: Ellenőrizd, hogy az eredmény NEM None
    assert result is not None
    # TODO: Ellenőrizd, hogy az eredmény 0-e?

    assert result == 0
    assert result is not None


def test_is_prime_multiple_asserts():
    """7. Több assert egy tesztben - prímszám ellenőrzés"""
    # TODO: Hozz létre egy NumberValidator példányt
    validator = NumberValidator()
    # TODO: Hívd meg az is_prime metódust prímszámmal
    result = validator.is_prime(3)
    # TODO: Ellenőrizd több assert-tel:
    #      - Az eredmény True
    #      - Az eredmény boolean típusú
    #      - Az eredmény nem egyenlő False-szal
    assert result 
    assert isinstance(result, bool) #-
    assert result != False

