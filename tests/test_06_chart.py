import database
from chart_tab import ChartTab


def test_draw_builds_bars_from_db():
    database.session.add(database.Trip(car='Kia Rio', year=2024, distance=500,
                                       consumption=8, price=50, total=2000))
    database.session.commit()
    tab = ChartTab()
    tab.draw()
    assert len(tab._bars) == 1
