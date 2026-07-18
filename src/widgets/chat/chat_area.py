from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QScrollArea,
    QSizePolicy,
)

from .chat_message import ChatMessage


class ChatArea(QWidget):
    """
    Professional chat container.
    """

    def __init__(self):
        super().__init__()

        self.setup_ui()

    def setup_ui(self):

        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)

        self.scroll = QScrollArea()
        self.scroll.setWidgetResizable(True)
        self.scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        self.scroll.setFrameShape(QScrollArea.NoFrame)

        self.container = QWidget()
        self.container.setSizePolicy(
            QSizePolicy.Expanding,
            QSizePolicy.Expanding
        )

        self.messages_layout = QVBoxLayout(self.container)
        self.messages_layout.setSpacing(18)
        self.messages_layout.setContentsMargins(
            20,
            20,
            20,
            20
        )

        self.messages_layout.addStretch()

        self.scroll.setWidget(self.container)

        layout.addWidget(self.scroll)

    def add_user_message(self, text):

        bubble = ChatMessage(text, True)

        self.messages_layout.insertWidget(
            self.messages_layout.count() - 1,
            bubble
        )

        self.scroll_to_bottom()

    def add_ai_message(self, text):

        bubble = ChatMessage(text, False)

        self.messages_layout.insertWidget(
            self.messages_layout.count() - 1,
            bubble
        )

        self.scroll_to_bottom()

    def scroll_to_bottom(self):

        scrollbar = self.scroll.verticalScrollBar()

        scrollbar.setValue(
            scrollbar.maximum()
        )

    def clear_messages(self):

        while self.messages_layout.count() > 1:

            item = self.messages_layout.takeAt(0)

            if item.widget():
                item.widget().deleteLater()