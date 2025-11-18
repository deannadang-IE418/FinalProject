
import sys
from pathlib import Path

from PySide6.QtWidgets import QApplication, QLabel
from PySide6.QtUiTools import QUiLoader
from PySide6.QtCore import QFile
from PySide6.QtGui import QPixmap


def load_ui(path):
    """Helper function to load a .ui file."""
    ui_file = QFile(str(path))
    if not ui_file.open(QFile.ReadOnly):
        return None

    loader = QUiLoader()
    window = loader.load(ui_file)
    ui_file.close()
    return window


def main():
    app = QApplication(sys.argv)

    base_dir = Path(__file__).resolve().parent
    ui_path = base_dir / "InterfacePrototypeNoInternet.ui"

    # Load the UI
    window = load_ui(ui_path)
    if window is None:
        sys.exit(1)

    # ---------------------------------------------------
    # Attach NoInternet.png to QLabel "NoInternet"
    # ---------------------------------------------------
    no_internet_label = window.findChild(QLabel, "NoInternet")
    image_path = base_dir / "NoInternet.png"

    if no_internet_label:
        pixmap = QPixmap(str(image_path))
        if not pixmap.isNull():
            no_internet_label.setPixmap(pixmap)
            no_internet_label.setScaledContents(True)

    # Show window
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
