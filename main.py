#"C:\Users\casey\OneDrive\Desktop\Arcanum"
#git add .
#git commit -m "Add character backgrounds"
#git push
#python -m PyInstaller --onefile --windowed --name "Arcanum Ultima" --noconfirm main.py

import sys
from PyQt6.QtWidgets import QApplication
from ui.main_window import MainWindow
from ui.theme_manager import apply_theme

if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setStyle("Fusion")

    apply_theme(app, "dark")

    window = MainWindow()
    window.showMaximized()

    sys.exit(app.exec())