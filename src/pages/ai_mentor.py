from PySide6.QtWidgets import QWidget, QLabel, QVBoxLayout


class AIMentorPage(QWidget):

    def __init__(self):
        super().__init__()

        layout = QVBoxLayout(self)

        title = QLabel("🤖 AI Mentor")
        title.setStyleSheet("font-size:24px; font-weight:bold;")

        layout.addWidget(title)
        layout.addStretch()