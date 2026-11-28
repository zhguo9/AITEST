import visibility

def test_store_visible_at_500_m():
    assert visibility.is_store_visible(500) is True

def test_store_visible_at_499_m():
    assert visibility.is_store_visible(499) is True

def test_store_visible_at_501_m():
    assert visibility.is_store_visible(501) is False