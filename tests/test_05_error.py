from input_tab import InputTab


def test_total_negative_value_returns_none():
    tab = InputTab()
    tab.distance.setText('-100')
    tab.consumption.setText('8')
    tab.price.setText('50')
    assert tab._total() is None
