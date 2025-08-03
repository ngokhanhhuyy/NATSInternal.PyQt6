from PyQt6.QtCore import *
from PyQt6.QtGui import *
from PyQt6.QtGui import QFocusEvent
from PyQt6.QtWidgets import *
from .edit import Edit, VariantColor

class LineEdit(QLineEdit, Edit):
    _margin = 4
    _padding = 8
    _borderWidth = 1
    _borderRadius = 5

    def __init__(self, variantColor: VariantColor = "indigo", parent: QWidget | None = None):
        super().__init__(parent)
        self.setVariantColor(variantColor)
        self.setObjectName(self._getComputedObjectName())
        self.setStyleSheet(self._getComputedStyleSheet(self.objectName()))
        
        self._shadowEffect = QGraphicsDropShadowEffect()
        self._shadowEffect.setBlurRadius(20)
        self._shadowEffect.setOffset(0, 0)
        self._shadowEffect.setEnabled(False)
        self.setGraphicsEffect(self._shadowEffect)

    def focusInEvent(self, a0: QFocusEvent | None) -> None:
        self._shadowEffect.setEnabled(True)
        return super().focusInEvent(a0)
    

    def focusOutEvent(self, a0: QFocusEvent | None) -> None:
        self._shadowEffect.setEnabled(False)
        return super().focusOutEvent(a0)
