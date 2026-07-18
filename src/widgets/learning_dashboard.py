from PySide6.QtWidgets import (
    QWidget,
    QLabel,
    QHBoxLayout,
    QSizePolicy,
)

from src.services import ProgressService


class StatLabel(QLabel):

    def __init__(self, text=""):
        super().__init__(text)

        self.setStyleSheet("""
        QLabel{
            background:#202225;
            border:1px solid #333;
            border-radius:8px;
            padding:8px 14px;
            color:white;
            font-size:13px;
            font-weight:600;
        }
        """)


class LearningDashboard(QWidget):

    def __init__(self):

        super().__init__()

        self.progress = ProgressService()

        self.setSizePolicy(
            QSizePolicy.Expanding,
            QSizePolicy.Fixed
        )

        layout = QHBoxLayout(self)

        layout.setContentsMargins(0,0,0,0)
        layout.setSpacing(10)

        self.level = StatLabel()
        self.domain = StatLabel()
        self.xp = StatLabel()
        self.path = StatLabel()
        self.questions = StatLabel()

        layout.addWidget(self.level)
        layout.addWidget(self.domain)
        layout.addWidget(self.xp)
        layout.addWidget(self.path)
        layout.addWidget(self.questions)

        layout.addStretch()

        self.set_level("Beginner")
        self.set_domain("General")

        self.refresh()

    def refresh(self):

        data = self.progress.get()

        self.xp.setText(
            f"⭐ {data['xp']} XP"
        )

        self.path.setText(
            f"📚 {data['current_path']}"
        )

        self.questions.setText(
            f"❓ {data['questions']}"
        )

    def set_level(self, level):

        self.level.setText(
            f"🎯 {level}"
        )

    def set_domain(self, domain):

        self.domain.setText(
            f"🛡 {domain}"
        )