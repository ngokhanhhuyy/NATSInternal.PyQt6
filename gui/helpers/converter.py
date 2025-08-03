from PyQt6 import QtGui

class Converter:
    @staticmethod
    def convertQColorToQssString(color: QtGui.QColor) -> str:
        return f"{color.red(), color.green(), color.blue(), color.alpha()}"
