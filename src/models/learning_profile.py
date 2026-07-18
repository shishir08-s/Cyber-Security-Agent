from dataclasses import dataclass


@dataclass
class LearningProfile:
    level: str = "Beginner"
    domain: str = "General"
    language: str = "English"