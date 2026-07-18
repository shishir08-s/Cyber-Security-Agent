import json
from pathlib import Path


class RoadmapService:

    def __init__(self):

        self.file = Path("data/roadmap.json")
        self.roadmap = self.load()

    def load(self):

        with open(self.file, "r", encoding="utf-8") as f:
            return json.load(f)

    def save(self):

        with open(self.file, "w", encoding="utf-8") as f:
            json.dump(self.roadmap, f, indent=4)

    def get_all(self):

        return self.roadmap

    def get_topic(self, topic_id):

        for section, topics in self.roadmap.items():

            for topic in topics:

                if topic["id"] == topic_id:

                    topic["section"] = section

                    return topic

        return None

    def complete_topic(self, topic_id):

        for section, topics in self.roadmap.items():

            for index, topic in enumerate(topics):

                if topic["id"] != topic_id:
                    continue

                topic["status"] = "completed"

                if index + 1 < len(topics):

                    next_topic = topics[index + 1]

                    if next_topic["status"] == "locked":
                        next_topic["status"] = "current"

                self.save()

                return True

        return False