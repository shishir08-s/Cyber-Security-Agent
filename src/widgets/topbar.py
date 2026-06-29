"""
CyberMentor AI
Top Navigation Bar
"""

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QFrame,
    QLabel,
    QHBoxLayout,
    QLineEdit,
    QPushButton,
)


class TopBar(QFrame):
    def __init__(self):
        super().__init__()

        self.setObjectName("TopBar")
        self.setFixedHeight(70)

        layout = QHBoxLayout(self)

        title = QLabel("CyberMentor AI")
        title.setObjectName("TopBarTitle")

        layout.addWidget(title)

        layout.addStretch()

        self.search = QLineEdit()
        self.search.setPlaceholderText(
            "Search commands, tools, notes..."
        )
        self.search.setFixedWidth(300)

        layout.addWidget(self.search)

        self.profile = QPushButton("👤 Shishir")

        layout.addWidget(self.profile)