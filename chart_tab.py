from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QComboBox,
                             QPushButton, QLabel)
from PyQt5.QtCore import Qt
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
from database import session, Trip, CARS


class ChartTab(QWidget):
    def __init__(self):
        super().__init__()
        lay = QVBoxLayout(self)

        flt = QHBoxLayout()
        self.f_car = QComboBox()
        self.f_car.addItem('Все')
        self.f_car.addItems(CARS)
        self.f_year = QComboBox()
        self._reload_years()
        btn = QPushButton('Показать диаграмму')
        btn.clicked.connect(self.draw)
        for w in (QLabel('Автомобиль:'), self.f_car,
                  QLabel('Год:'), self.f_year, btn):
            flt.addWidget(w)
        lay.addLayout(flt)

        self._bars, self._rows = [], []
        self.figure = Figure(figsize=(6, 4))
        self.canvas = FigureCanvas(self.figure)
        lay.addWidget(self.canvas)

        self.canvas.mpl_connect('button_press_event', self.on_click)
        self.canvas.mpl_connect('motion_notify_event', self.on_move)

    def _reload_years(self):
        selected = self.f_year.currentText()
        years = sorted({r.year for r in session.query(Trip).all()})
        self.f_year.clear()
        self.f_year.addItem('Все')
        for y in years:
            self.f_year.addItem(str(y))
        if self.f_year.findText(selected) >= 0:
            self.f_year.setCurrentText(selected)

    def draw(self):
        self._reload_years()
        q = session.query(Trip)
        if self.f_car.currentText() != 'Все':
            q = q.filter(Trip.car == self.f_car.currentText())
        if self.f_year.currentText() != 'Все':
            q = q.filter(Trip.year == int(self.f_year.currentText()))
        rows = q.order_by(Trip.year, Trip.car).all()

        self.figure.clear()
        ax = self.figure.add_subplot(111)
        self._bars, self._rows = [], []
        if not rows:
            ax.text(0.5, 0.5, 'Нет данных', ha='center', va='center')
        else:
            labels = [f'{r.car}\n{r.year}' for r in rows]
            vals = [r.total for r in rows]
            bars = ax.bar(range(len(vals)), vals, color='#e07a2f')
            ax.set_xticks(range(len(labels)))
            ax.set_xticklabels(labels, rotation=45, ha='right', fontsize=8)
            ax.set_ylabel('Затраты на топливо, руб')
            ax.set_title('Затраты на топливо')
            ax.grid(axis='y', alpha=0.3)
            self._bars, self._rows = bars, rows
        self.figure.tight_layout()
        self.canvas.draw()

    def on_click(self, event):
        if event.inaxes and self._bars:
            for bar, row in zip(self._bars, self._rows):
                if bar.contains(event)[0]:
                    self.setWindowTitle(
                        f'{row.car} {row.year}: {row.total:.2f} руб')
                    break

    def on_move(self, event):
        if event.inaxes and self._bars:
            over = any(bar.contains(event)[0] for bar in self._bars)
            self.canvas.setCursor(Qt.PointingHandCursor if over else Qt.ArrowCursor)
