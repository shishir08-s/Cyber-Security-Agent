"""
Main Window for CyberMentor AI
"""

from PySide6.QtWidgets import (
    QMainWindow,
    QWidget,
    QHBoxLayout,
    QVBoxLayout,
    QStatusBar,
    QStackedWidget,
)

from src.core.constants import (
    APP_NAME,
    WINDOW_WIDTH,
    WINDOW_HEIGHT,
)

from src.app.theme import THEME

from src.widgets import Sidebar, TopBar
from src.pages import DashboardPage


class MainWindow(QMainWindow):

    def __init__(self):
        super().__init__()

        self.setWindowTitle(APP_NAME)
        self.resize(WINDOW_WIDTH, WINDOW_HEIGHT)

        self.setStyleSheet(THEME)

        self.setup_ui()

    def setup_ui(self):

        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        root_layout = QHBoxLayout(central_widget)

        # ==========================
        # Sidebar
        # ==========================

        self.sidebar = Sidebar()
        root_layout.addWidget(self.sidebar)

        # ==========================
        # Right Side
        # ==========================

        right_layout = QVBoxLayout()

        # Top Bar
        self.topbar = TopBar()
        right_layout.addWidget(self.topbar)

        # Pages
        self.pages = QStackedWidget()

        self.dashboard = DashboardPage()

        self.pages.addWidget(self.dashboard)

        right_layout.addWidget(self.pages)

        root_layout.addLayout(right_layout)

        # ==========================
        # Status Bar
        # ==========================

        status = QStatusBar()
        status.showMessage("Ready")
        self.setStatusBar(status)