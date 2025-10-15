from unittest.mock import Mock
from lib.task_formatter import *

def test_format_incomplete_task():
    task = Mock()
    task.title = "Wash dishes"
    task.complete = False
    formatter = TaskFormatter(task)
    assert formatter.format() == "[ ] Wash dishes"

def test_format_complete_task():
    task = Mock()
    task.title = "Tidy up bedroom"
    task.complete = True
    formatter = TaskFormatter(task)
    assert formatter.format() == "[x] Tidy up bedroom"