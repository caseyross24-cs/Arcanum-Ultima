from PyQt6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QPushButton,
    QButtonGroup
)
from PyQt6.QtCore import pyqtSignal

class Sidebar(QWidget):

    page_selected = pyqtSignal(str)

    def __init__(self, parent=None):
        super().__init__(parent)

        self.setFixedWidth(160)
        self.setObjectName("sidebar")

        layout = QVBoxLayout(self)

        self.button_group = QButtonGroup(self)
        self.button_group.setExclusive(True)

        self.page_buttons = {}

        for index, name in enumerate([
            "Character Sheet",
            "Race",
            "Background",
            "Attributes",
            "Skills",
            "Equipment"
        ]):
            button = QPushButton(name)
            button.setCheckable(True)

            self.page_buttons[name] = button

            self.button_group.addButton(button, index)
            button.clicked.connect(lambda checked, n=name: self.page_selected.emit(n))
            layout.addWidget(button)

        self.page_buttons["Character Sheet"].setChecked(True)

        layout.addStretch()