from PyQt6.QtCore import *
from PyQt6.QtGui import *
from PyQt6.QtWidgets import *
import uuid
from typing import Literal

type VariantColor = Literal["blue"] | Literal["red"] | Literal["indigo"]

class Edit:
    _padding = 8
    _borderWidth = 1
    _borderWidthWhenFocused = 1
    _borderRadius = 7

    def __init__(self):
        super().__init__()
        self._variantColor: VariantColor = "indigo"

    def getVariantColor(self) -> VariantColor:
        return self._variantColor
    
    def setVariantColor(self, variantColor: VariantColor) -> None:
        self._variantColor = variantColor
    
    def _getColor(self) -> QColor:
        match self._variantColor:
            case "blue":
                return QColor(13, 110, 253)
            case "red":
                return QColor(220, 53, 69)
            case "indigo":
                return QColor(133, 64, 245)
            case _:
                raise Exception("Not implemented")
            
    def _getQssColor(self) -> str:
        color = self._getColor()
        return f"rgba({color.red()}, {color.green()}, {color.blue()}, {color.alpha()})"
    
    def _getComputedObjectName(self) -> str:
        return f"{self.__class__.__name__}{uuid.uuid4()}"
    
    def _getComputedStyleSheet(self, objectName: str) -> str:
        return f"""
            LineEdit#{objectName} {{
                background: rgb(255, 255, 255);
                border: {self._borderWidth}px solid rgb(194, 199, 204);
                border-radius: {self._borderRadius}px;
                margin: {self._borderWidthWhenFocused}px;
                padding: {self._padding}px;
            }}

            LineEdit#{objectName}:focus {{
                border-color: {self._getQssColor()};
                border-width: {self._borderWidthWhenFocused}px;
                margin: 0px;
            }}"""