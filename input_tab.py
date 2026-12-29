from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QComboBox,
                             QLineEdit, QPushButton, QLabel, QMessageBox)
from database import session, Trip, CARS


class InputTab(QWidget):
    def __init__(self):
        super().__init__()
        lay = QVBoxLayout(self)

        self.car = QComboBox()
        self.car.addItems(CARS)
        self.year = QLineEdit()
        self.year.setPlaceholderText('Год')
        self.distance = QLineEdit()
        self.distance.setPlaceholderText('Пробег, км')
        self.consumption = QLineEdit()
        self.consumption.setPlaceholderText('Расход, л на 100 км')
        self.price = QLineEdit()
        self.price.setPlaceholderText('Цена 1 л топлива, руб')
        self.result = QLabel('Затраты на топливо: —')

        for lbl, w in [('Автомобиль:', self.car), ('Год:', self.year),
                       ('Пробег:', self.distance), ('Расход:', self.consumption),
                       ('Цена топлива:', self.price)]:
            row = QHBoxLayout()
            row.addWidget(QLabel(lbl))
            row.addWidget(w)
            lay.addLayout(row)

        b1 = QPushButton('Рассчитать затраты')
        b1.clicked.connect(self.calc)
        b2 = QPushButton('Сохранить в БД')
        b2.clicked.connect(self.save)
        for w in (self.result, b1, b2):
            lay.addWidget(w)
        lay.addStretch()

    def _total(self):
        try:
            distance = float(self.distance.text())
            consumption = float(self.consumption.text())
            price = float(self.price.text())
        except ValueError:
            return None
        if distance < 0 or consumption < 0 or price < 0:
            return None
        return distance * consumption / 100 * price

    def calc(self):
        t = self._total()
        if t is None:
            QMessageBox.warning(self, 'Ошибка', 'Заполните числовые поля неотрицательными числами')
        else:
            self.result.setText(f'Затраты на топливо: {t:.2f} руб')

    def save(self):
        t = self._total()
        if t is None or not self.year.text().isdigit():
            QMessageBox.warning(self, 'Ошибка', 'Заполните все поля корректно')
            return
        session.add(Trip(car=self.car.currentText(),
                         year=int(self.year.text()),
                         distance=float(self.distance.text()),
                         consumption=float(self.consumption.text()),
                         price=float(self.price.text()),
                         total=t))
        session.commit()
        QMessageBox.information(self, 'Готово', 'Запись сохранена')
        self.result.setText('Затраты на топливо: —')
        for e in (self.year, self.distance, self.consumption, self.price):
            e.clear()
