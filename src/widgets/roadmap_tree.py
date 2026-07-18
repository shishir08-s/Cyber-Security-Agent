from PySide6.QtCore import Qt, Signal
from PySide6.QtWidgets import QTreeWidget, QTreeWidgetItem

from src.services import RoadmapService


class RoadmapTree(QTreeWidget):

    topic_selected = Signal(str)

    def __init__(self):
        super().__init__()

        self.service = RoadmapService()

        self.setHeaderHidden(True)
        self.setIndentation(20)

        self.load_roadmap()

        self.itemDoubleClicked.connect(self.on_item_clicked)

    def load_roadmap(self):

        self.clear()

        roadmap = self.service.get_all()

        for section_name, topics in roadmap.items():

            section = QTreeWidgetItem([f"📁 {section_name}"])
            section.setExpanded(True)

            for topic in topics:

                status = topic["status"]

                if status == "completed":
                    icon = "✅"

                elif status == "current":
                    icon = "▶"

                else:
                    icon = "🔒"

                item = QTreeWidgetItem(
                    [f"{icon} {topic['title']}"]
                )

                item.setData(0, Qt.UserRole, topic["id"])

                section.addChild(item)

            self.addTopLevelItem(section)

    def on_item_clicked(self, item, column):

        topic_id = item.data(0, Qt.UserRole)

        if topic_id:
            self.topic_selected.emit(topic_id)

    def refresh(self):

        self.load_roadmap()