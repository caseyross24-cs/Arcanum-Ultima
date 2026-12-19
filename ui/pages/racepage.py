from PyQt6.QtWidgets import QWidget, QFrame, QLabel, QPushButton, QVBoxLayout, QHBoxLayout, QScrollArea, QComboBox
from PyQt6.QtCore import pyqtSignal

from game_data.races import RACES

class RacePage(QWidget):

    character_changed = pyqtSignal()
    message = pyqtSignal(str, str)

    def __init__(self, character):
        super().__init__()

        self.character = character

        layout = QVBoxLayout(self)

        scroll_area = QScrollArea()
        scroll_area.setWidgetResizable(True)

        container = QWidget()
        cards_layout = QVBoxLayout(container)
        cards_layout.setSpacing(20)
        cards_layout.setContentsMargins(15, 15, 15, 15)

        for i, (race_name, race_data) in enumerate(RACES.items()):
            if i > 0:
                separator = QFrame()
                separator.setFrameShape(QFrame.Shape.HLine)
                separator.setObjectName("raceSeparator")
                cards_layout.addWidget(separator)

            card = self.create_race_card(race_name, race_data)
            cards_layout.addWidget(card)

        cards_layout.addStretch()

        self.active_choice_label = None
        self.active_choice_dropdown = None

        scroll_area.setWidget(container)
        layout.addWidget(scroll_area)

    

    def set_character(self, character):
        self.character = character
    
    def create_race_card(self, race_name, race_data):
        card = QFrame()
        card.setObjectName("raceCard")
        card_layout = QVBoxLayout(card)

        # race name
        name = QLabel(race_name.replace("_"," ").upper())
        name.setObjectName("raceName")

        # race description
        description = QLabel(race_data.get("description"))
        description.setObjectName("raceDescription")
        description.setWordWrap(True)

        # race features
        feature_title = QLabel("FEATURES")
        features = QLabel(race_data.get("feature_description"))
        features.setWordWrap(True)

        # race modifiers
        modifiers = QLabel(self.format_modifiers(race_data))
        modifiers.setWordWrap(True)

        # add widgets
        card_layout.addWidget(name)
        card_layout.addWidget(description)
        card_layout.addWidget(feature_title)
        card_layout.addWidget(features)
        card_layout.addWidget(modifiers)

        # subraces
        subraces = race_data.get("subraces", {})

        if subraces:
            card_layout.addWidget(QLabel("SUBRACES"))

            subrace_layout = QHBoxLayout()

            for subrace_name, subrace_data in subraces.items():
                subrace_card = self.create_subrace_card(race_name, subrace_name, subrace_data)
                subrace_layout.addWidget(subrace_card)

            card_layout.addLayout(subrace_layout, 1)

        return card

    def create_subrace_card(self, race_name, subrace_name, subrace_data):
        card = QFrame()
        card.setObjectName("subraceCard")

        card_layout = QVBoxLayout(card)
        header_layout = QHBoxLayout()
        info_layout = QVBoxLayout()

        # Subrace name
        name = QLabel(subrace_name.replace("_", " ").upper())
        name.setObjectName("subraceName")

        # Subrace modifiers
        modifiers = QLabel(self.format_modifiers(subrace_data))
        modifiers.setWordWrap(True)

        # Select button
        button = QPushButton("Select")
        button.setFixedWidth(100)

        # Choice widgets
        choice_label = QLabel("Additional Choice:")
        choice_dropdown = QComboBox()
        choice_dropdown.activated.connect(
            lambda index: self.select_choice(choice_dropdown)
        )

        choice_label.hide()
        choice_dropdown.hide()

        # Connect button
        button.clicked.connect(
            lambda checked: self.select_subrace(
                race_name,
                subrace_name,
                choice_label,
                choice_dropdown
            )
        )

        # Information layout
        info_layout.addWidget(name)
        info_layout.addWidget(modifiers)

        # Header layout
        header_layout.addLayout(info_layout, 1)
        header_layout.addWidget(button)

        # Card layout
        card_layout.addLayout(header_layout)
        card_layout.addWidget(choice_label)
        card_layout.addWidget(choice_dropdown)

        return card

    def format_modifiers(self, data):

        modifier_types = (
            "attribute",
            "skill",
            "ability",
            "other"
        )

        lines = []

        for target_type in modifier_types:

            for target, value in data.get(target_type, {}).items():

                name = target.replace("_", " ").title()

                if isinstance(value, (int, float)):
                    lines.append(f"{name}: {value:+}")
                else:
                    lines.append(f"{name}: {value}")

        return "\n".join(lines)

    def display_choices(self, race, subrace, label, dropdown):
        dropdown.clear()

        subrace_data = RACES[race]["subraces"][subrace]
        choices = subrace_data.get("choices", {})

        if not choices:
            label.hide()
            dropdown.hide()
            return

        dropdown.addItem("Select an option", None)

        for category, options in choices.items():
            label.setText(category.replace("_", " ").title())
            
            for option in options:
                dropdown.addItem(
                    option.replace("_", " ").title(),
                    (category, option)
                )

        label.show()
        dropdown.show()

    def select_subrace(self, race, subrace, label, dropdown):
        if self.active_choice_label is not None:
            self.active_choice_label.hide()

        if self.active_choice_dropdown is not None:
            self.active_choice_dropdown.hide()

        self.active_choice_label = label
        self.active_choice_dropdown = dropdown

        self.character.set_race(race, subrace)
        self.display_choices(race, subrace, label, dropdown)
        self.character_changed.emit()

        self.message.emit(f"Subrace set to {subrace.replace("_", " ").title()}", "SUCCESS")

    def select_choice(self, dropdown):
        data = dropdown.currentData()

        if data is None:
            return

        category, choice = data

        self.character.set_subrace_choice(category, choice)

        self.character_changed.emit()

        self.message.emit(
            f"{category.title()} set to {choice.title()}",
            "SUCCESS"
        )