from input_tab import InputTab


def test_calc_shows_result_in_label():
    tab = InputTab()
    tab.distance.setText('500')
    tab.consumption.setText('8')
    tab.price.setText('50')
    tab.calc()
    assert '2000.00' in tab.result.text()
