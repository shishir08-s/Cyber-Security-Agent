"""
CyberMentor AI
Dashboard Card Widget
"""

from PySide6.QtWidgets import (
    QFrame,
    QLabel,
    QPushButton,
    QVBoxLayout,
)


class DashboardCard(QFrame):
    """
    Reusable dashboard card widget.
    """

    def __init__(self, title: str, description: str, button_text: str):
        super().__init__()

        self.setObjectName("DashboardCard")
        self.setFixedSize(300, 180)

        layout = QVBoxLayout()

        title_label = QLabel(title)
        title_label.setObjectName("CardTitle")

        description_label = QLabel(description)
        description_label.setWordWrap(True)

        button = QPushButton(button_text)

        layout.addWidget(title_label)
        layout.addWidget(description_label)
        layout.addStretch()
        layout.addWidget(button)

        self.setLayout(layout)