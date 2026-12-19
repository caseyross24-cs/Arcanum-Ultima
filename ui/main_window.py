from PyQt6.QtWidgets import QMainWindow, QWidget, QHBoxLayout, QStackedWidget
from ui.menu_bar import Menu_Bar
from ui.console import Console
from character import Character
from .sidebar import Sidebar
from ui.pages.character_sheet import CharacterSheet
from ui.pages.racepage import RacePage
from ui.pages.backgroundpage import BackgroundPage
from ui.pages.attributepage import AttributePage

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()  

        self.character = Character(name="Tic")

        self.setWindowTitle("Arcanum Ultima")
        self.resize(1200, 800)

        self.menu_bar =  Menu_Bar(self)
        self.setMenuBar(self.menu_bar)

        #self.menu_bar.new_action.triggered.connect(self.new_character)
        #self.menu_bar.load_action.triggered.connect(self.load)
        #self.menu_bar.save_action.triggered.connect(self.save)
        self.menu_bar.exit_action.triggered.connect(self.close)


        self.central_widget = QWidget()
        self.setCentralWidget(self.central_widget)

        main_layout = QHBoxLayout(self.central_widget)

        self.sidebar = Sidebar()
        self.sidebar.setFixedWidth(180)
        main_layout.addWidget(self.sidebar)

        self.pages = QStackedWidget()
        main_layout.addWidget(self.pages, 1)

        self.console = Console()
        self.console.setMinimumWidth(250)
        self.console.setMaximumWidth(400)
        main_layout.addWidget(self.console)

        # character sheet
        self.character_sheet = CharacterSheet(self.character)
        self.pages.addWidget(self.character_sheet)

        # race page
        self.race_page = RacePage(self.character)
        self.pages.addWidget(self.race_page)
        self.race_page.character_changed.connect(self.character_sheet.refresh)
        self.race_page.message.connect(self.console.log)

        # background page
        self.background_page = BackgroundPage(self.character)
        self.pages.addWidget(self.background_page)
        self.background_page.character_changed.connect(self.character_sheet.refresh)

        # attribute page
        self.attribute_page = AttributePage(self.character)
        self.pages.addWidget(self.attribute_page)
        self.attribute_page.character_changed.connect(self.character_sheet.refresh)

        self.page_map = {
            "Character Sheet": self.character_sheet,
            "Race": self.race_page,
            "Background": self.background_page,
            "Attributes": self.attribute_page,
            #"Skills": self.skills_page,
            #"Equipment": self.equipment_page
        }

        self.sidebar.page_selected.connect(self.switch_page)

        self.console.log("MAIN WINDOW LOADED", "SUCCESS")


    def switch_page(self, page_name):
        if page_name in self.page_map:
            self.pages.setCurrentWidget(self.page_map[page_name])

    def new_character(self):
        character = Character()
        self.set_character(character)

    def set_character(self, character):
        self.character = character

        self.character_sheet.set_character(character)
        self.race_page.set_character(character)
        self.background_page.set_character(character)
        self.attribute_page.set_character(character)






