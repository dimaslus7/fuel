import database
from chart_tab import ChartTab


def test_draw_builds_bars_from_db():
    database.session.add(database.Trip(car='Kia Rio', year=2024, distance=500,
                                       consumption=8, price=50, total=2000))
    database.session.commit()
    tab = ChartTab()
    tab.draw()
    assert len(tab._bars) == 1


def test_draw_keeps_selected_year():
    database.session.add_all([
        database.Trip(car='Kia Rio', year=2024, distance=500,
                      consumption=8, price=50, total=2000),
        database.Trip(car='Kia Rio', year=2025, distance=600,
                      consumption=8, price=50, total=2400),
    ])
    database.session.commit()
    tab = ChartTab()
    tab.f_year.setCurrentText('2024')
    tab.draw()
    assert tab.f_year.currentText() == '2024'
    assert len(tab._bars) == 1
    assert tab._rows[0].year == 2024
