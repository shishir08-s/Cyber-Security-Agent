from PySide6.QtCore import QTimer
from PySide6.QtWidgets import QWidget, QLabel, QHBoxLayout


class LoadingWidget(QWidget):
    """
    Animated loading widget.
    """

    def __init__(self):
        super().__init__()

        self.frames = [
            "🤖 Thinking",
            "🤖 Thinking.",
            "🤖 Thinking..",
            "🤖 Thinking..."
        ]

        self.index = 0

        layout = QHBoxLayout(self)

        self.label = QLabel(self.frames[0])
        self.label.setStyleSheet("""
            font-size:15px;
            color:#A0A0A0;
            padding:8px;
        """)

        layout.addWidget(self.label)
        layout.addStretch()

        self.timer = QTimer(self)
        self.timer.timeout.connect(self.animate)

    def animate(self):
        self.index = (self.index + 1) % len(self.frames)
        self.label.setText(self.frames[self.index])

    def start(self):
        self.timer.start(350)

    def stop(self):
        self.timer.stop()