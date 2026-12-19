from pathlib import Path

THEME_DIR = Path(__file__).parent / "themes"


def apply_theme(app, theme="dark"):
    filepath = THEME_DIR / f"{theme}.qss"

    app.setStyleSheet(
        filepath.read_text(encoding="utf-8")
    )