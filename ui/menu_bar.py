from PyQt6.QtWidgets import QMenuBar


class Menu_Bar(QMenuBar):
    def __init__(self, parent):
        super().__init__(parent)

        # Menus
        self.file_menu = self.addMenu("File")
        self.edit_menu = self.addMenu("Edit")
        self.view_menu = self.addMenu("View")
        self.settings_menu = self.addMenu("Settings")

        # File actions
        self.new_action = self.file_menu.addAction("New Character")
        self.load_action = self.file_menu.addAction("Load Character")
        self.save_action = self.file_menu.addAction("Save Character")

        self.file_menu.addSeparator()

        self.export_action = self.file_menu.addAction("Export")
        self.exit_action = self.file_menu.addAction("Exit")

        # Keyboard shortcuts
        self.new_action.setShortcut("Ctrl+N")
        self.load_action.setShortcut("Ctrl+O")
        self.save_action.setShortcut("Ctrl+S")