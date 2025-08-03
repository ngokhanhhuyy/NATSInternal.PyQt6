from PyQt6.QtWidgets import QWidget, QProxyStyle, QStyle, QStyleOption
from PyQt6.QtCore import QSize

class QLineEditStyle(QProxyStyle):
    def sizeFromContents(
        self,
        type: QStyle.ContentsType,
        option: QStyleOption | None,
        size: QSize,
        widget: QWidget | None = None
    ) -> QSize:
        size = super().sizeFromContents(type, option, size, widget)
        if type == QStyle.ContentsType.CT_LineEdit:
            size.setHeight(38)
        return size