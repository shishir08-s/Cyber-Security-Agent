from datetime import datetime

import markdown

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QWidget,
    QLabel,
    QVBoxLayout,
    QHBoxLayout,
    QFrame,
    QSizePolicy,
)


class ChatMessage(QWidget):
    """
    Modern chat bubble with Markdown support.
    """

    def __init__(self, text: str, is_user: bool = False):
        super().__init__()

        self.text = text
        self.is_user = is_user

        self.setup_ui()

    def setup_ui(self):

        outer = QHBoxLayout(self)
        outer.setContentsMargins(10, 6, 10, 6)

        bubble = QFrame()

        # Make AI messages much wider than user messages
        if self.is_user:
            bubble.setMaximumWidth(700)
        else:
            bubble.setMaximumWidth(1200)

        bubble.setSizePolicy(
            QSizePolicy.Expanding,
            QSizePolicy.Maximum,
        )

        if self.is_user:

            bubble.setStyleSheet("""
            QFrame{
                background:#2563EB;
                border-radius:16px;
            }
            """)

        else:

            bubble.setStyleSheet("""
            QFrame{
                background:#2D2D2D;
                border-radius:16px;
            }
            """)

        layout = QVBoxLayout(bubble)
        layout.setContentsMargins(16, 12, 16, 12)

        role = QLabel(
            "👤 You" if self.is_user else "🤖 CyberMentor"
        )

        role.setStyleSheet("""
        QLabel{
            color:#A0AEC0;
            font-size:12px;
            font-weight:bold;
        }
        """)

        html = markdown.markdown(
            self.text,
            extensions=[
                "fenced_code",
                "tables",
                "nl2br",
            ],
        )

        message = QLabel()

        message.setTextFormat(Qt.RichText)
        message.setOpenExternalLinks(True)
        message.setWordWrap(True)
        message.setText(html)

        message.setTextInteractionFlags(
            Qt.TextSelectableByMouse
        )

        message.setSizePolicy(
            QSizePolicy.Expanding,
            QSizePolicy.Preferred,
        )

        message.setStyleSheet("""
        QLabel{
            color:white;
            font-size:15px;
            line-height:150%;
        }
        """)

        timestamp = QLabel(
            datetime.now().strftime("%H:%M")
        )

        timestamp.setAlignment(Qt.AlignRight)

        timestamp.setStyleSheet("""
        QLabel{
            color:#888;
            font-size:11px;
        }
        """)

        layout.addWidget(role)
        layout.addWidget(message)
        layout.addWidget(timestamp)

        # -------------------------
        # Alignment
        # -------------------------

        if self.is_user:

            outer.addStretch(2)
            outer.addWidget(bubble)

        else:

            outer.addWidget(bubble, 1)

            outer.addStretch(1)