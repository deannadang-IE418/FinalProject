import sys
from pathlib import Path

from PySide6.QtWidgets import QApplication, QLabel, QPushButton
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


def load_images_into(window, base_dir):
    """Loads images into any UI (EN, ES, CN)."""
    # SeekShelter.png
    seek_label = window.findChild(QLabel, "SeekShelter")
    seek_image = base_dir / "SeekShelter.png"
    if seek_label:
        pixmap = QPixmap(str(seek_image))
        if not pixmap.isNull():
            seek_label.setPixmap(pixmap)
            seek_label.setScaledContents(True)

    # EvacRoute.png
    evac_label = window.findChild(QLabel, "EvacRoute")
    evac_image = base_dir / "EvacRoute.png"
    if evac_label:
        pixmap = QPixmap(str(evac_image))
        if not pixmap.isNull():
            evac_label.setPixmap(pixmap)
            evac_label.setScaledContents(True)


def main():
    app = QApplication(sys.argv)

    base_dir = Path(__file__).resolve().parent

    # Load English UI
    ui_path = base_dir / "InterfacePrototype.ui"
    window = load_ui(ui_path)
    if window is None:
        sys.exit(1)

    # Load images into English UI
    load_images_into(window, base_dir)

    # ---------------------------------------------------
    # 🌐 Spanish Button → InterfacePrototypeES.ui
    # ---------------------------------------------------
    language_button_es = window.findChild(QPushButton, "LanguageButtonES")
    if language_button_es:
        def switch_to_spanish():
            spanish_path = base_dir / "InterfacePrototypeES.ui"
            spanish_window = load_ui(spanish_path)
            if spanish_window is not None:
                window.spanish_window = spanish_window
                load_images_into(spanish_window, base_dir)
                spanish_window.show()
                window.close()
        language_button_es.clicked.connect(switch_to_spanish)

    # ---------------------------------------------------
    # 🇨🇳 Chinese Button → InterfacePrototypeCN.ui
    # ---------------------------------------------------
    language_button_cn = window.findChild(QPushButton, "LanguageButtonCN")
    if language_button_cn:
        def switch_to_chinese():
            chinese_path = base_dir / "InterfacePrototypeCN.ui"
            chinese_window = load_ui(chinese_path)
            if chinese_window is not None:
                window.chinese_window = chinese_window
                load_images_into(chinese_window, base_dir)
                chinese_window.show()
                window.close()
        language_button_cn.clicked.connect(switch_to_chinese)

    # ---------------------------------------------------

    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
