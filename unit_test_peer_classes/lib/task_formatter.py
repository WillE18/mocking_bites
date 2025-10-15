class TaskFormatter:
    def __init__(self, task):
        self.task = task

    def format(self):
        if self.task.complete:
            return f"[x] {self.task.title}"
        return f"[ ] {self.task.title}"

