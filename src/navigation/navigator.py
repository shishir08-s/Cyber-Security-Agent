"""
CyberMentor AI
Application Navigator
"""


class Navigator:

    def __init__(self):
        self.pages = None

    def set_pages(self, pages):
        self.pages = pages

    def go_to(self, index):
        if self.pages:
            self.pages.setCurrentIndex(index)