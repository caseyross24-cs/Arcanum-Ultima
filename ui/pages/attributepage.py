from PyQt6.QtWidgets import QWidget, QFrame, QScrollArea, QGridLayout, QVBoxLayout, QHBoxLayout, QVBoxLayout, QLabel, QPushButton
from PyQt6.QtCore import pyqtSignal

from game_data.attribute_descriptions import ATTRIBUTE_DESCRIPTIONS

class AttributePage(QWidget):

    character_changed = pyqtSignal()

    def __init__(self, character):
        super().__init__()

        self.character = character

        layout = QVBoxLayout(self)
        container = QWidget()

        scroll_area = QScrollArea()
        scroll_area.setWidgetResizable(True)

        # attribute title
        attribute_title = QLabel("ATTRIBUTES")
        attribute_title.setObjectName("attributeTitle")
        layout.addWidget(attribute_title)

        # description
        description = QLabel("There are 8 main attributes which affect all skills throughout the game. All attributes start at 5 and can reach a maximum of 10 and a minimum of 1. At a score of 5 the attributes modifier is 0 and increases or decreases from that point. At level 1, 3, 5, 7, and 9 all players are granted 1 additional  attribute point.")
        description.setWordWrap(True)
        description.setObjectName("attributeDescription")
        layout.addWidget(description)

        # attribute editor
        editor = self.create_editor(container)
        layout.addLayout(editor)

        # attribute descriptions
        attribute_descriptions = self.create_attribute_descriptions(container)
        layout.addWidget(attribute_descriptions)
        
        scroll_area.setWidget(container)
        layout.addWidget(scroll_area)

    def set_character(self, character):
            self.character = character

    def create_editor(self, container):
        container_layout = QGridLayout()
        for i, attribute in enumerate(ATTRIBUTE_DESCRIPTIONS):
            row = i // 4
            col = (i % 4) * 4
            attribute_name = QLabel(attribute.title())
            container_layout.addWidget(attribute_name, row, col)

            minus = QPushButton("-")
            minus.clicked.connect(lambda checked, a=attribute: self.modify_attribute(a, -1))
            container_layout.addWidget(minus, row, col + 1)

            score = QLabel("5")
            container_layout.addWidget(score, row, col + 2)

            plus = QPushButton("+")
            plus.clicked.connect(lambda checked, a=attribute: self.modify_attribute(a, 1))
            container_layout.addWidget(plus, row, col + 3)

        return container_layout

    def create_attribute_descriptions(self, container):
        container_layout = QVBoxLayout(container)

        for attribute, item in ATTRIBUTE_DESCRIPTIONS.items():
            attribute_box = QHBoxLayout()
            separator = QFrame()
            separator.setObjectName("separator")

            name = QLabel(attribute)
            name.setFixedWidth(200)
            attribute_box.addWidget(name)

            item_box = QVBoxLayout()
            item_box.stretch(1)
            item_box.addWidget(QLabel(f"Description: {item.get("description")}"))
            item_box.addWidget(QLabel(f"Score of 1: {item.get("score_1")}"))
            item_box.addWidget(QLabel(f"Score of 10: {item.get("score_10")}"))
            attribute_box.addLayout(item_box)

            container_layout.addLayout(attribute_box)
            container_layout.addWidget(separator)


        return container

    def modify_attribute(self, attribute, points):
         self.character.modify_attribute(attribute, points)
         print(attribute)
         self.character_changed.emit()