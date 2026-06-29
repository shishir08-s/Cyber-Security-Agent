from PySide6.QtWidgets import QWidget, QLabel, QVBoxLayout


class KaliPage(QWidget):

    def __init__(self):
        super().__init__()

        layout = QVBoxLayout(self)
        layout.addWidget(QLabel("🐉 Kali Linux"))
        layout.addStretch()