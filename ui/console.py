from PyQt6.QtWidgets import (
    QWidget, QTextEdit, QVBoxLayout,
    QLabel, QPushButton
)
from html import escape

class Console(QWidget):

    def __init__(self, parent=None):
        super().__init__(parent)

        layout = QVBoxLayout(self)

        self.title = QLabel("Console")

        self.output = QTextEdit()
        self.output.setReadOnly(True)

        self.clear_button = QPushButton("Clear Console")
        self.clear_button.clicked.connect(self.output.clear)

        layout.addWidget(self.title)
        layout.addWidget(self.output)
        layout.addWidget(self.clear_button)

    def log(self, message, level="INFO"):

        colors = {
            "INFO": "#AAAAAA",
            "SUCCESS": "#4CAF50",
            "WARNING": "#E5B93C",
            "ERROR": "#FF5555"
        }

        color = colors.get(level, "#AAAAAA")

        self.output.append(
            f'<span style="color: {color};">'
            f'[{escape(level)}] {escape(message)}'
            f'</span>'
        )