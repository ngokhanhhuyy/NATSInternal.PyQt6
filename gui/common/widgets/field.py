from PyQt6.QtGui import *
from PyQt6.QtGui import *
from PyQt6.QtWidgets import *
from .line_edit import LineEdit

type EditWidget = LineEdit | QTextEdit | QComboBox

class Field[TEditWidget: EditWidget](QWidget):
    def __init__(self, editWidget: TEditWidget, parent: QWidget | None = None):
        super().__init__(parent)
        
        self._editWidget: TEditWidget = editWidget
        
    def initializeUi(self):
        layout = QVBoxLayout()
        self.setLayout(layout)

        