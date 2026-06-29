"""
CyberMentor AI
Sidebar Navigation
"""

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QFrame,
    QLabel,
    QPushButton,
    QVBoxLayout,
)


class Sidebar(QFrame):
    """
    Left navigation panel.
    """

    def __init__(self):
        super().__init__()

        self.setObjectName("Sidebar")
        self.setFixedWidth(220)

        layout = QVBoxLayout(self)

        title = QLabel("CyberMentor AI")
        title.setAlignment(Qt.AlignCenter)
        title.setObjectName("SidebarTitle")

        layout.addWidget(title)
        layout.addSpacing(20)

        self.buttons = []

        pages = [
            "🏠 Dashboard",
            "🤖 AI Mentor",
            "🛡 Roadmap",
            "🐉 Kali Linux",
            "💻 Projects",
            "🧪 Labs",
            "📓 Notes",
            "🔗 GitHub",
            "⚙ Settings",
        ]

        for page in pages:
            button = QPushButton(page)
            button.setMinimumHeight(40)

            layout.addWidget(button)

            self.buttons.append(button)

        layout.addStretch()