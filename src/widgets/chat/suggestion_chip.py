from PySide6.QtCore import Qt, Signal
from PySide6.QtWidgets import QPushButton


class SuggestionChip(QPushButton):
    """
    Clickable AI suggestion chip.
    """

    selected = Signal(str)

    def __init__(self, text: str):
        super().__init__(text)

        self.question = text

        self.setCursor(Qt.PointingHandCursor)

        self.setStyleSheet("""
        QPushButton{
            background:#303134;
            color:white;
            border:1px solid #4A4A4A;
            border-radius:18px;
            padding:10px 18px;
            font-size:14px;
        }

        QPushButton:hover{
            background:#3B82F6;
            border:1px solid #3B82F6;
        }

        QPushButton:pressed{
            background:#2563EB;
        }
        """)

        self.clicked.connect(self.emit_question)

    def emit_question(self):
        self.selected.emit(self.question)