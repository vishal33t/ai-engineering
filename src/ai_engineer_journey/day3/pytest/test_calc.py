from calc import add
def test_calc_pos():
    assert add(4,5) == 9
def test_calc_neg():
    assert add(-6,-6) == -12
def test_calc_zero():
    assert add(0,4) == 4        
