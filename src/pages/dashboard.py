"""
CyberMentor AI
Dashboard Page
"""

from PySide6.QtWidgets import (
    QWidget,
    QLabel,
    QVBoxLayout,
    QGridLayout,
)

from src.widgets import DashboardCard


class DashboardPage(QWidget):

    def __init__(self):
        super().__init__()

        self.setup_ui()

    def setup_ui(self):

        main_layout = QVBoxLayout(self)

        # ==========================
        # Welcome Section
        # ==========================

        title = QLabel("Welcome Back, Shishir 👋")
        title.setStyleSheet("""
            font-size:30px;
            font-weight:bold;
        """)

        subtitle = QLabel(
            "Continue your cybersecurity journey."
        )

        subtitle.setStyleSheet("""
            font-size:15px;
            color:gray;
        """)

        main_layout.addWidget(title)
        main_layout.addWidget(subtitle)
        main_layout.addSpacing(25)

        # ==========================
        # Dashboard Cards
        # ==========================

        grid = QGridLayout()

        ai_card = DashboardCard(
            "🤖",
            "AI Mentor",
            "Ask Gemini or Grok anything."
        )

        roadmap_card = DashboardCard(
            "🛡",
            "Roadmap",
            "Continue your learning path."
        )

        kali_card = DashboardCard(
            "🐉",
            "Kali Hub",
            "Explore Kali Linux tools."
        )

        projects_card = DashboardCard(
            "💻",
            "Projects",
            "Build cybersecurity projects."
        )

        progress_card = DashboardCard(
            "📈",
            "Progress",
            "Track your learning progress."
        )

        notes_card = DashboardCard(
            "📝",
            "Notes",
            "Store your cybersecurity notes."
        )

        grid.addWidget(ai_card, 0, 0)
        grid.addWidget(roadmap_card, 0, 1)
        grid.addWidget(kali_card, 0, 2)

        grid.addWidget(projects_card, 1, 0)
        grid.addWidget(progress_card, 1, 1)
        grid.addWidget(notes_card, 1, 2)

        main_layout.addLayout(grid)
        main_layout.addStretch()