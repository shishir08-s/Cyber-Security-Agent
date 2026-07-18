from PySide6.QtCore import Signal
from PySide6.QtWidgets import (
    QWidget,
    QPushButton,
    QHBoxLayout,
)


class LessonControls(QWidget):

    learn_clicked = Signal()
    practice_clicked = Signal()
    quiz_clicked = Signal()
    complete_clicked = Signal()

    def __init__(self):
        super().__init__()

        layout = QHBoxLayout(self)

        self.learn = QPushButton("📖 Learn")
        self.practice = QPushButton("💻 Practice")
        self.quiz = QPushButton("📝 Quiz")
        self.complete = QPushButton("✅ Complete Lesson")

        buttons = [
            self.learn,
            self.practice,
            self.quiz,
            self.complete,
        ]

        for button in buttons:

            button.setMinimumHeight(42)

            layout.addWidget(button)

        self.learn.clicked.connect(
            self.learn_clicked.emit
        )

        self.practice.clicked.connect(
            self.practice_clicked.emit
        )

        self.quiz.clicked.connect(
            self.quiz_clicked.emit
        )

        self.complete.clicked.connect(
            self.complete_clicked.emit
        )