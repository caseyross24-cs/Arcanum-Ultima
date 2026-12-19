from PyQt6.QtWidgets import QWidget, QLabel, QFrame, QVBoxLayout

class CharacterSheet(QWidget):
    def __init__(self, character = None, parent = None):
        super().__init__(parent)

        self.character = character

        layout = QVBoxLayout(self)

        self.name_label = QLabel()
        self.size_label = QLabel()
        self.race_label = QLabel()
        self.subrace_label = QLabel()
        self.background_label = QLabel()

        layout.addWidget(self.name_label)
        layout.addWidget(self.size_label)
        layout.addWidget(self.race_label)
        layout.addWidget(self.subrace_label)
        layout.addWidget(self.background_label)

        layout.addStretch()

        self.refresh()

    def set_character(self, character):
        self.character = character

    def refresh(self):
        if self.character is None:
            return

        self.name_label.setText(f"Name: {self.character.name}")
        self.size_label.setText(f"Size: {self.character.size}")
        self.race_label.setText(f"Race: {self.character.race_name}")
        self.subrace_label.setText(f"Subrace: {self.character.subrace_name}")
        self.background_label.setText(f"Background:  {self.character.background_name}")