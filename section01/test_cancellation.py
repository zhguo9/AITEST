import cancellation

def test_can_cancel_at_14_minutes():
    assert cancellation.can_cancel(14) is True

def test_can_cancel_at_15_minutes():
    assert cancellation.can_cancel(15) is False

def test_can_cancel_at_16_minutes():
    assert cancellation.can_cancel(16) is False