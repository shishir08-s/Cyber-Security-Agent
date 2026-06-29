"""
CyberMentor AI

Application Entry

Author: Shishir Pokharel
Version: 0.1.0
"""

import sys

from PySide6.QtWidgets import QApplication

from src.app.main_window import MainWindow


def run():

    app = QApplication(sys.argv)

    window = MainWindow()

    window.show()

    sys.exit(app.exec())