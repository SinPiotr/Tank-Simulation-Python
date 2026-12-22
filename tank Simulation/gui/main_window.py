import sys
from PyQt5.QtWidgets import QApplication, QWidget, QPushButton, QLabel
from PyQt5.QtCore import Qt, QTimer, QPointF
from PyQt5.QtGui import QPainter, QColor, QPen, QPainterPath
from gui.tank_view import TankDraw

class MainWindow(QWidget):
    def __init__(self):
        super().__init__()
        # setting window size and bacground color
        self.setWindowTitle("Brewery simulation")
        self.setFixedSize(900, 600)
        self.setStyleSheet("background-color: #222;")

        # setting timer
        self.timer = QTimer()
        self.timer.timeout.connect(self.MainLoop)

        # adding tanks, pipes and other stuf
        self.tank1 = TankDraw(50, 50, 100, 200, QColor(0, 120, 255, 200), name="tank1")
        

    def MainLoop(self):
        self.update()

    def paintEvent(self, event):
        p = QPainter(self)
        p.setRenderHint(QPainter.Antialiasing)

        self.tank1.DrawTank(p)


