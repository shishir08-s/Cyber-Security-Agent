"""
CyberMentor AI
Professional AI Mentor
(Rebuilt Version)
"""

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QWidget,
    QLabel,
    QPushButton,
    QLineEdit,
    QVBoxLayout,
    QHBoxLayout,
    QComboBox,
    QApplication,
    QFrame,
    QSizePolicy,
    QSplitter,
)

from src.controllers import AIController

from src.widgets import LearningDashboard

from src.widgets.chat import (
    ChatArea,
    LoadingWidget,
    SuggestionChip,
)
class AIMentorPage(QWidget):

    def __init__(self):
        super().__init__()

        self.controller = AIController()

        self.loading = None

        self.setup_ui()
        self.connect_signals()
        self.show_welcome_message()
            # ======================================================
    # UI
    # ======================================================

    def setup_ui(self):

        main_layout = QVBoxLayout(self)

        main_layout.setContentsMargins(15, 15, 15, 15)
        main_layout.setSpacing(12)

        # ==================================================
        # HEADER
        # ==================================================

        header = QHBoxLayout()

        title = QLabel("🤖 CyberMentor AI")

        title.setStyleSheet("""
        QLabel{
            font-size:30px;
            font-weight:bold;
        }
        """)

        header.addWidget(title)

        header.addStretch()

        self.provider = QComboBox()
        self.provider.addItems(
            self.controller.providers()
        )
        self.provider.setMinimumWidth(150)

        self.level = QComboBox()
        self.level.addItems([
            "Beginner",
            "Intermediate",
            "Advanced",
        ])

        self.domain = QComboBox()
        self.domain.addItems([
            "General",
            "Python",
            "Networking",
            "Web Security",
            "Kali Linux",
            "OSINT",
            "Digital Forensics",
            "Reverse Engineering",
        ])

        self.status = QLabel("🟢 Ready")

        header.addWidget(self.provider)
        header.addWidget(self.level)
        header.addWidget(self.domain)
        header.addWidget(self.status)

        main_layout.addLayout(header)
                # ==================================================
        # COMPACT DASHBOARD
        # ==================================================

        self.dashboard = LearningDashboard()

        self.dashboard.set_level("Beginner")
        self.dashboard.set_domain("General")

        main_layout.addWidget(self.dashboard)
                # ==================================================
        # LESSON TOOLBAR
        # ==================================================

        lesson_bar = QHBoxLayout()

        self.learn_btn = QPushButton("📖 Learn")
        self.practice_btn = QPushButton("💻 Practice")
        self.quiz_btn = QPushButton("📝 Quiz")
        self.complete_btn = QPushButton("✅ Complete Lesson")

        for button in (
            self.learn_btn,
            self.practice_btn,
            self.quiz_btn,
            self.complete_btn,
        ):
            button.setMinimumHeight(40)
            lesson_bar.addWidget(button)

        lesson_bar.addStretch()

        main_layout.addLayout(lesson_bar)

        # ==================================================
        # SUGGESTED QUESTIONS
        # ==================================================

        suggestion_frame = QFrame()

        suggestion_frame.setStyleSheet("""
        QFrame{
            background:#202225;
            border-radius:10px;
        }
        """)

        suggestion_layout = QHBoxLayout(suggestion_frame)

        suggestion_layout.setContentsMargins(12,8,12,8)

        title = QLabel("🔥 Suggested")

        title.setStyleSheet("""
        font-weight:bold;
        """)

        suggestion_layout.addWidget(title)

        self.sql_chip = SuggestionChip("SQL Injection")
        self.nmap_chip = SuggestionChip("Explain Nmap")
        self.python_chip = SuggestionChip("Python for Hackers")
        self.linux_chip = SuggestionChip("Linux Commands")
        self.owasp_chip = SuggestionChip("OWASP Top 10")

        suggestion_layout.addWidget(self.sql_chip)
        suggestion_layout.addWidget(self.nmap_chip)
        suggestion_layout.addWidget(self.python_chip)
        suggestion_layout.addWidget(self.linux_chip)
        suggestion_layout.addWidget(self.owasp_chip)

        suggestion_layout.addStretch()

        main_layout.addWidget(suggestion_frame)

        # ==================================================
        # CHAT SPLITTER
        # ==================================================

        splitter = QSplitter(Qt.Vertical)

        splitter.setChildrenCollapsible(False)

        # =============================
        # CHAT
        # =============================

        self.chat = ChatArea()

        self.chat.setSizePolicy(
            QSizePolicy.Expanding,
            QSizePolicy.Expanding,
        )

        splitter.addWidget(self.chat)
                # =============================
        # INPUT PANEL
        # =============================

        input_widget = QWidget()

        input_layout = QHBoxLayout(input_widget)

        input_layout.setContentsMargins(8, 8, 8, 8)
        input_layout.setSpacing(10)

        self.input = QLineEdit()

        self.input.setPlaceholderText(
            "Ask CyberMentor AI anything..."
        )

        self.input.setMinimumHeight(46)

        self.send = QPushButton("Send")
        self.clear = QPushButton("Clear")

        self.send.setMinimumHeight(46)
        self.clear.setMinimumHeight(46)

        self.send.setMinimumWidth(110)
        self.clear.setMinimumWidth(110)

        input_layout.addWidget(self.input)
        input_layout.addWidget(self.send)
        input_layout.addWidget(self.clear)

        splitter.addWidget(input_widget)

        # ==================================================
        # SPLITTER SIZE
        # ==================================================

        splitter.setStretchFactor(0, 8)
        splitter.setStretchFactor(1, 1)

        splitter.setSizes([800, 90])

        main_layout.addWidget(splitter, 1)
            # ======================================================
    # SIGNALS
    # ======================================================

    def connect_signals(self):

        # Chat
        self.send.clicked.connect(self.send_message)
        self.clear.clicked.connect(self.clear_chat)
        self.input.returnPressed.connect(self.send_message)

        # Suggestion Chips
        self.sql_chip.selected.connect(self.use_suggestion)
        self.nmap_chip.selected.connect(self.use_suggestion)
        self.python_chip.selected.connect(self.use_suggestion)
        self.linux_chip.selected.connect(self.use_suggestion)
        self.owasp_chip.selected.connect(self.use_suggestion)

        # Learning Settings
        self.level.currentTextChanged.connect(self.on_level_changed)
        self.domain.currentTextChanged.connect(self.on_domain_changed)

        # Lesson Buttons
        self.learn_btn.clicked.connect(self.learn_mode)
        self.practice_btn.clicked.connect(self.practice_mode)
        self.quiz_btn.clicked.connect(self.quiz_mode)
        self.complete_btn.clicked.connect(self.complete_lesson)
            # ======================================================
    # SUGGESTION
    # ======================================================

    def use_suggestion(self, question):

        self.input.setText(question)
        self.send_message()


    # ======================================================
    # LEVEL
    # ======================================================

    def on_level_changed(self, level):

        self.controller.set_level(level)

        self.dashboard.set_level(level)


    # ======================================================
    # DOMAIN
    # ======================================================

    def on_domain_changed(self, domain):

        self.controller.set_domain(domain)

        self.dashboard.set_domain(domain)
            # ======================================================
    # LESSONS
    # ======================================================

    def learn_mode(self):

        self.chat.add_ai_message(
            "# 📖 Learn Mode\n\nChoose a roadmap topic to begin learning."
        )


    def practice_mode(self):

        self.chat.add_ai_message(
            "# 💻 Practice Mode\n\nPractice questions will appear here."
        )


    def quiz_mode(self):

        self.chat.add_ai_message(
            "# 📝 Quiz Mode\n\nQuiz system coming next."
        )


    def complete_lesson(self):

        self.chat.add_ai_message(
            "✅ Lesson marked as completed."
        )

        self.dashboard.refresh()
            # ======================================================
    # SEND MESSAGE
    # ======================================================

    def send_message(self):

        message = self.input.text().strip()

        if not message:
            return

        provider = self.provider.currentText()

        self.chat.add_user_message(message)

        self.input.clear()

        self.status.setText("🟡 Thinking...")

        QApplication.processEvents()

        if self.loading is None:

            self.loading = LoadingWidget()

            self.chat.messages_layout.insertWidget(
                self.chat.messages_layout.count() - 1,
                self.loading
            )

        self.loading.start()

        QApplication.processEvents()

        response = self.controller.ask(
            provider,
            message
        )

        self.loading.stop()

        self.loading.deleteLater()

        self.loading = None

        self.chat.add_ai_message(response)

        self.status.setText("🟢 Ready")

        self.dashboard.refresh()
            # ======================================================
    # CLEAR CHAT
    # ======================================================

    def clear_chat(self):

        self.chat.clear_messages()

        self.show_welcome_message()

        self.dashboard.refresh()

        self.status.setText("🟢 Ready")
            # ======================================================
    # WELCOME
    # ======================================================

    def show_welcome_message(self):

        welcome = (
            "# 👋 Welcome to CyberMentor AI\n\n"

            "I'm your personal Cybersecurity Mentor.\n\n"

            "### What can I help you learn?\n\n"

            "- 🛡 Ethical Hacking\n"
            "- 🌐 Networking\n"
            "- 🐧 Kali Linux\n"
            "- 🐍 Python for Cybersecurity\n"
            "- 🔐 Web Security\n"
            "- 📂 Digital Forensics\n"
            "- 🚩 Capture The Flag (CTF)\n\n"

            "Use the lesson buttons above or ask me anything."
        )

        self.chat.add_ai_message(welcome)