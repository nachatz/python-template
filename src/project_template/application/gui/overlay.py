from __future__ import annotations
from PySide6.QtWidgets import QWidget, QLabel, QApplication
from PySide6.QtCore import Qt, QRect
from PySide6.QtGui import QFont


class OverlayWindow(QWidget):
    def __init__(self) -> None:
        super().__init__()
        self._init_window()
        self._init_ui()

    def _init_window(self) -> None:
        self.setWindowFlags(
            Qt.FramelessWindowHint
            | Qt.WindowStaysOnTopHint
            | Qt.Tool
        )
        self.setAttribute(Qt.WA_TranslucentBackground)
        self.setAttribute(Qt.WA_TransparentForMouseEvents)
        self.setGeometry(QRect(50, 50, 300, 120))

    def _init_ui(self) -> None:
        label = QLabel("Souls/min: 0", self)
        label.setFont(QFont("Segoe UI", 18))
        label.setStyleSheet("color: white;")
        label.move(20, 40)