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

from src.pages import (
    DashboardPage,
    AIMentorPage,
    RoadmapPage,
    KaliPage,
    ProjectsPage,
    LabsPage,
    NotesPage,
    GitHubPage,
    SettingsPage,
)

from src.navigation import Navigator


class MainWindow(QMainWindow):

    def __init__(self):
        super().__init__()

        self.setWindowTitle(APP_NAME)
        self.resize(WINDOW_WIDTH, WINDOW_HEIGHT)
        self.setStyleSheet(THEME)

        self.navigator = Navigator()

        self.setup_ui()

    def setup_ui(self):

        # ==========================
        # Central Widget
        # ==========================

        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        root_layout = QHBoxLayout(central_widget)

        # ==========================
        # Sidebar
        # ==========================

        self.sidebar = Sidebar()
        root_layout.addWidget(self.sidebar)

        # ==========================
        # Right Layout
        # ==========================

        right_layout = QVBoxLayout()

        self.topbar = TopBar()
        right_layout.addWidget(self.topbar)

        # ==========================
        # Pages
        # ==========================

        self.pages = QStackedWidget()

        self.dashboard = DashboardPage()
        self.ai_mentor = AIMentorPage()
        self.roadmap = RoadmapPage()
        self.kali = KaliPage()
        self.projects = ProjectsPage()
        self.labs = LabsPage()
        self.notes = NotesPage()
        self.github = GitHubPage()
        self.settings = SettingsPage()

        self.pages.addWidget(self.dashboard)
        self.pages.addWidget(self.ai_mentor)
        self.pages.addWidget(self.roadmap)
        self.pages.addWidget(self.kali)
        self.pages.addWidget(self.projects)
        self.pages.addWidget(self.labs)
        self.pages.addWidget(self.notes)
        self.pages.addWidget(self.github)
        self.pages.addWidget(self.settings)

        right_layout.addWidget(self.pages)

        root_layout.addLayout(right_layout)

        # ==========================
        # Status Bar
        # ==========================

        status = QStatusBar()
        status.showMessage("Ready")
        self.setStatusBar(status)

        # ==========================
        # Navigator
        # ==========================

        self.navigator.set_pages(self.pages)

        # ==========================
        # Signals
        # ==========================

        self.roadmap.lesson_requested.connect(
            self.open_lesson
        )

        for index, button in enumerate(self.sidebar.buttons):
            button.clicked.connect(
                lambda checked=False, i=index: self.pages.setCurrentIndex(i)
            )

    # =====================================
    # Roadmap -> AI Mentor
    # =====================================

    def open_lesson(self, topic):

        self.pages.setCurrentWidget(self.ai_mentor)

        self.ai_mentor.start_lesson(topic)