import sys
from PyQt5.QtWidgets import QApplication, QWidget, QPushButton, QLabel
from PyQt5.QtCore import Qt, QTimer, QPointF
from PyQt5.QtGui import QPainter, QColor, QPen, QPainterPath
from gui.main_window import MainWindow


app = QApplication(sys.argv)
okno = MainWindow()
okno.show()
sys.exit(app.exec_())
