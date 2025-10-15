# File: lib/secret_diary.py

class SecretDiary:
    def __init__(self, diary):
        self.diary = diary

    def read(self):
        if self.diary.locked:
            raise Exception("Go away!")
        return self.diary.contents

    def lock(self):
        self.diary.locked = True

    def unlock(self):
        self.diary.locked = False
