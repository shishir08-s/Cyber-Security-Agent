"""
CyberMentor AI
Dashboard Page
"""

from PySide6.QtWidgets import (
    QWidget,
    QGridLayout,
)

from src.widgets import DashboardCard


class DashboardPage(QWidget):
    def __init__(self):
        super().__init__()

        layout = QGridLayout(self)

        cards = [
            ("Roadmap", "Continue your cybersecurity roadmap.", "Open"),
            ("AI Mentor", "Ask Gemini or Grok anything.", "Launch"),
            ("Projects", "Practice real-world cybersecurity.", "View"),
            ("Kali Linux", "Commands and tools reference.", "Explore"),
        ]

        row = 0
        col = 0

        for title, description, button in cards:

            card = DashboardCard(
                title,
                description,
                button,
            )

            layout.addWidget(card, row, col)

            col += 1

            if col > 1:
                col = 0
                row += 1