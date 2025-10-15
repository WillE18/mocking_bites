from lib.task_list import TaskList
from unittest.mock import Mock

def test_task_list_initially_empty():
    task_list = TaskList()
    assert task_list.tasks == []


def test_tasks_initially_not_all_complete():
    task_list = TaskList()
    assert task_list.all_complete() == False


def test_add_one_task_to_task_list():
    task_list = TaskList()
    task = Mock()
    task_list.add(task)
    assert task_list.all() == [task]


def test_add_multiple_tasks_to_task_list():
    task_list = TaskList()
    task = Mock()
    task2 = Mock()
    task3 = Mock()
    task_list.add(task)
    task_list.add(task2)
    task_list.add(task3)
    assert task_list.all() == [task, task2, task3]

def test_all_complete_when_no_tasks_added():
    task_list = TaskList()
    assert task_list.all_complete() == False

def test_all_complete_with_all_tasks_complete():
    task_list = TaskList()
    task = Mock()
    task.is_complete.return_value = True
    task2 = Mock()
    task2.is_complete.return_value = True
    task3 = Mock()
    task3.is_complete.return_value = True
    task_list.add(task)
    task_list.add(task2)
    task_list.add(task3)
    assert task_list.all_complete() == True

def test_all_complete_with_some_tasks_complete():
    task_list = TaskList()
    task = Mock()
    task.is_complete.return_value = True
    task2 = Mock()
    task2.is_complete.return_value = False
    task3 = Mock()
    task3.is_complete.return_value = True
    task4 = Mock()
    task4.is_complete.return_value = False
    task_list.add(task)
    task_list.add(task2)
    task_list.add(task3)
    assert task_list.all_complete() == False