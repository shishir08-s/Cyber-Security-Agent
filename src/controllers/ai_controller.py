from src.services import AIManager
from src.services import ProgressService
from src.services import RoadmapService

from src.models import LearningProfile


class AIController:

    def __init__(self):

        self.ai = AIManager()
        self.profile = LearningProfile()

        self.progress = ProgressService()
        self.roadmap = RoadmapService()

        self.current_topic_id = None

    # --------------------------------
    # Providers
    # --------------------------------

    def providers(self):

        return self.ai.available_providers()

    # --------------------------------
    # Profile
    # --------------------------------

    def set_level(self, level):

        self.profile.level = level

    def set_domain(self, domain):

        self.profile.domain = domain

    # --------------------------------
    # Start Lesson
    # --------------------------------

    def start_topic(self, topic_id):

        topic = self.roadmap.get_topic(topic_id)

        if topic is None:
            return None

        self.current_topic_id = topic_id

        self.profile.domain = topic["section"]

        self.progress.start_topic(
            topic["section"],
            topic["title"]
        )

        return topic

    # --------------------------------
    # Ask AI
    # --------------------------------

    def ask(self, provider, question):

        prompt = f"""
Learning Level:
{self.profile.level}

Cybersecurity Domain:
{self.profile.domain}

Current Topic:
{self.progress.get()['current_topic']}

User Question:
{question}

Teach from beginner to advanced.

Always include:

1. Explanation

2. Practical Example

3. Real World Usage

4. Summary
"""

        response = self.ai.ask(provider, prompt)

        self.progress.add_xp(10)

        return response

    # --------------------------------
    # Complete Lesson
    # --------------------------------

    def complete_current_topic(self):

        if self.current_topic_id is None:
            return False

        topic = self.roadmap.get_topic(
            self.current_topic_id
        )

        if topic is None:
            return False

        self.roadmap.complete_topic(
            self.current_topic_id
        )

        self.progress.complete_topic(
            topic["title"]
        )

        return True

    # --------------------------------
    # Progress
    # --------------------------------

    def get_progress(self):

        return self.progress.get()