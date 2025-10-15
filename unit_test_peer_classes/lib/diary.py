# File: lib/diary.py

class Diary:
    def __init__(self, contents):
        self.contents = contents
        self.locked = True

    def read(self):
        return self.contents