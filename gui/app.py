from PyQt6.QtWidgets import *
from PyQt6.QtGui import *
from PyQt6.QtCore import *
from gui.assets.style import QLineEditStyle
from gui.views.sign_in_window import SignInWindow
import os
import sys

def startApp():
    app = QApplication(sys.argv)
    styleHint = QGuiApplication.styleHints()
    if (styleHint is not None):
        styleHint.setColorScheme(Qt.ColorScheme.Light)

    baseStyle = QStyleFactory.create("Fusion")
    app.setStyle(QLineEditStyle(baseStyle))

    qssFilePath = os.path.join(os.path.dirname(__file__), "assets", "style.qss")
    with open(qssFilePath, "r") as qssFile:
        app.setStyleSheet(qssFile.read())

    window = SignInWindow()
    window.show()
    sys.exit(app.exec())