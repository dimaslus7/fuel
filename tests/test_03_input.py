from PyQt5.QtWidgets import QMessageBox
from input_tab import InputTab
import database


def test_save_writes_trip(monkeypatch):
    monkeypatch.setattr(QMessageBox, 'information', lambda *a, **kw: None)
    tab = InputTab()
    tab.car.setCurrentText('Kia Rio')
    tab.year.setText('2024')
    tab.distance.setText('500')
    tab.consumption.setText('8')
    tab.price.setText('50')
    tab.save()
    trips = database.session.query(database.Trip).all()
    assert len(trips) == 1
    assert trips[0].car == 'Kia Rio'
    assert trips[0].year == 2024
    assert trips[0].total == 2000
