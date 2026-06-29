"""
CyberMentor AI
Professional Dashboard Card
"""

from PySide6.QtCore import Qt, Signal
from PySide6.QtWidgets import (
    QFrame,
    QLabel,
    QPushButton,
    QVBoxLayout,
)


class DashboardCard(QFrame):

    clicked = Signal()

    def __init__(
        self,
        icon: str,
        title: str,
        description: str,
        button_text: str = "Open"
    ):
        super().__init__()

        self.setObjectName("DashboardCard")
        self.setFixedSize(280, 180)

        layout = QVBoxLayout(self)

        # Icon
        icon_label = QLabel(icon)
        icon_label.setAlignment(Qt.AlignCenter)
        icon_label.setStyleSheet("font-size:36px;")

        # Title
        title_label = QLabel(title)
        title_label.setObjectName("CardTitle")
        title_label.setAlignment(Qt.AlignCenter)

        # Description
        description_label = QLabel(description)
        description_label.setWordWrap(True)
        description_label.setAlignment(Qt.AlignCenter)

        # Button
        self.button = QPushButton(button_text)
        self.button.clicked.connect(self.clicked.emit)

        layout.addWidget(icon_label)
        layout.addWidget(title_label)
        layout.addWidget(description_label)
        layout.addStretch()
        layout.addWidget(self.button)