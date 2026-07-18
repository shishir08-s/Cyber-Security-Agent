import json
from pathlib import Path


class ProgressService:

    def __init__(self):

        self.file = Path("data/user/progress.json")

        self.data = self.load()

    def load(self):

        if not self.file.exists():

            return {
                "xp": 0,
                "level": 1,
                "questions": 0,
                "current_path": "Not Started",
                "current_topic": "",
                "lessons_completed": 0,
                "completed_topics": []
            }

        with open(self.file, "r", encoding="utf-8") as f:

            data = json.load(f)

        data.setdefault("xp", 0)
        data.setdefault("level", 1)
        data.setdefault("questions", 0)
        data.setdefault("current_path", "Not Started")
        data.setdefault("current_topic", "")
        data.setdefault("lessons_completed", 0)
        data.setdefault("completed_topics", [])

        return data

    def save(self):

        self.file.parent.mkdir(parents=True, exist_ok=True)

        with open(self.file, "w", encoding="utf-8") as f:

            json.dump(self.data, f, indent=4)

    # --------------------------
    # XP
    # --------------------------

    def add_xp(self, amount):

        self.data["xp"] += amount
        self.data["questions"] += 1
        self.data["level"] = self.data["xp"] // 100 + 1

        self.save()

    # --------------------------
    # Lesson
    # --------------------------

    def start_topic(self, path, topic):

        self.data["current_path"] = path
        self.data["current_topic"] = topic

        self.save()

    def complete_topic(self, topic):

        if topic not in self.data["completed_topics"]:

            self.data["completed_topics"].append(topic)
            self.data["lessons_completed"] += 1
            self.add_xp(50)

    # --------------------------
    # Read
    # --------------------------

    def get(self):

        return self.data