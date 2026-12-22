from PyQt5.QtWidgets import QApplication, QWidget, QPushButton, QLabel
from PyQt5.QtCore import Qt, QTimer, QPointF
from PyQt5.QtGui import QPainter, QColor, QPen, QPainterPath
from model.tank import Tank

class TankDraw:
    def __init__(self, x, y, heigth, width, fluid_color, name=""):
        self.x = x
        self.y = y
        self.heigth = heigth
        self.width = width
        self.fluid_color = fluid_color
        self.tank_model = Tank()
        self.name = name
    



    def DrawTank(self, painter):
        
        c_level = self.tank_model.CurrentLevel()
        if c_level > 0:
            h_fluid = self.heigth * c_level
            y_start = self.y + self.heigth - h_fluid
            painter.setPen(Qt.NoPen)
            painter.setBrush(self.fluid_color)
            painter.drawRect(int(self.x + 3), int(y_start), int(self.width - 6), int(h_cieczy - 2))


        pen = QPen(Qt.white, 4)
        pen.setJoinStyle(Qt.MiterJoin)
        painter.setPen(pen)
        painter.setBrush(Qt.NoBrush)
        painter.drawRect(int(self.x), int(self.y), int(self.width), int(self.heigth))
        painter.setPen(Qt.white)
        painter.drawText(int(self.x), int(self.y - 10), self.name)

        

    # functions for checing pipe connections points
    def TopMiddlePipePoint(self):
        return(self.x + self.width / 2, self.y)

    def TopLeftPipePoiont(self):
        return (self.x + self.width / 4, self.y)

    def TopRigthPipePoint(self):
        return (self.x + 3 * self.width / 4, self.y)

    def BottomMiddlePipePoint(self):
        return (self.x + self.width / 2, self.y + self.heigth)