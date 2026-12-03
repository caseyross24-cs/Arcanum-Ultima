import tkinter as tk
from ui.character_creator import CharacterCreator

def start_window():
    root = tk.Tk()

    root.title("Arcanum Character Creator")
    root.state("zoomed")

    creator = CharacterCreator(root)

    root.mainloop()