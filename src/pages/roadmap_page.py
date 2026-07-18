from PySide6.QtCore import Signal
from PySide6.QtWidgets import QWidget, QLabel, QVBoxLayout

from src.widgets import RoadmapTree
from src.services import RoadmapService
from src.controllers import AIController


class RoadmapPage(QWidget):

    lesson_requested = Signal(str)

    def __init__(self):
        super().__init__()

        self.service = RoadmapService()
        self.controller = AIController()

        layout = QVBoxLayout(self)

        title = QLabel("📚 Cybersecurity Roadmap")
        title.setStyleSheet("""
            font-size:28px;
            font-weight:bold;
            padding:10px;
        """)

        self.tree = RoadmapTree()

        layout.addWidget(title)
        layout.addWidget(self.tree)

        self.tree.topic_selected.connect(self.topic_clicked)

    def topic_clicked(self, topic_id):

        topic = self.controller.start_topic(topic_id)

        if topic is None:
            return

        self.lesson_requested.emit(topic["title"])