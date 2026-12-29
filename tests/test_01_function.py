from input_tab import InputTab


def test_total_formula():
    tab = InputTab()
    tab.distance.setText('500')
    tab.consumption.setText('8')
    tab.price.setText('50')
    assert tab._total() == 2000
