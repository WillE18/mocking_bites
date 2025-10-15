import pytest
from unittest.mock import Mock
from lib.secret_diary import *
from lib.diary import *

def test_read_locked_diary():
    diary = Mock()
    diary.contents = "This is my content"
    diary.locked = True
    secret_diary = SecretDiary(diary)
    with pytest.raises(Exception) as err:
        secret_diary.read()
    err_msg = str(err.value)
    assert err_msg == "Go away!"

def test_read_unlocked_diary():
    diary = Mock()
    diary.contents = "This is my content"
    diary.locked = False
    secret_diary = SecretDiary(diary)
    assert secret_diary.read() == "This is my content"

def test_read_locked_diary_after_unlocking():
    diary = Mock()
    diary.contents = "This is my content"
    diary.locked = True
    secret_diary = SecretDiary(diary)
    secret_diary.unlock()
    secret_diary.lock()
    with pytest.raises(Exception) as err:
        secret_diary.read()
    err_msg = str(err.value)
    assert err_msg == "Go away!"