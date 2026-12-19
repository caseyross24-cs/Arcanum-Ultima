from PyQt6.QtWidgets import QWidget, QFrame, QScrollArea, QGridLayout, QHBoxLayout, QVBoxLayout, QLabel, QPushButton
from PyQt6.QtCore import pyqtSignal
from game_data.backgrounds import BACKGROUNDS

class BackgroundPage(QWidget):

    character_changed = pyqtSignal()

    def __init__(self, character):
        super().__init__()

        self.character = character

        layout = QVBoxLayout(self)

        scroll_area = QScrollArea()
        scroll_area.setWidgetResizable(True)

        background_title = QLabel("BACKGROUNDS")
        background_title.setObjectName("backgroundTitle")
        layout.addWidget(background_title)

        container = QWidget()
        container_layout = QGridLayout(container)
        container_layout.setColumnStretch(0, 1)
        container_layout.setColumnStretch(1, 1)


        for i, (name, background_data) in enumerate(BACKGROUNDS.items()):             
            background_card = self.create_background_card(name, background_data)

            container_layout.addWidget(background_card, i // 2, i % 2)

        scroll_area.setWidget(container)
        layout.addWidget(scroll_area)
        

    def set_character(self, character):
        self.character = character

    def create_background_card(self, background_name, background_data):
        card = QFrame()
        card.setObjectName("backgroundCard")
        card_layout = QHBoxLayout(card)
        background_layout = QVBoxLayout()
        card_layout.addLayout(background_layout)

        # background name
        name = QLabel(background_name.replace("_"," ").upper())
        name.setObjectName("backgroundName")
        
        # background description
        description = QLabel(background_data.get("description"))
        description.setWordWrap(True)

        # feature title
        feature_title = QLabel("Features")
        name.setObjectName("featureTitle")

        # feature description
        feature_description = QLabel(background_data.get("feature"))
        feature_description.setWordWrap(True)

        # select button
        button = QPushButton("Select")
        button.clicked.connect(lambda checked, n = background_name: self.select_background(n))
        button.setFixedWidth(100)

        # separator
        separator = QFrame()
        separator.setFrameShape(QFrame.Shape.HLine)
        separator.setObjectName("separator")

        # add widgets
        background_layout.addWidget(name)
        background_layout.addWidget(description)
        background_layout.addWidget(feature_title)
        background_layout.addWidget(feature_description)
        background_layout.addWidget(separator)

        card_layout.addWidget(button)

        return card


    def select_background(self, background_name):
        self.character.set_background(background_name)
        self.character_changed.emit()