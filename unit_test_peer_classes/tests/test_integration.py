import pytest
from lib.diary import *
from lib.secret_diary import *

def test_read_locked_diary_and_get_exception():
    diary = Diary("This is Will's secret diary!")
    secret_diary = SecretDiary(diary)
    with pytest.raises(Exception) as err:
        secret_diary.read()
    err_msg = str(err.value)
    assert err_msg == "Go away!"

def test_read_unlocked_diary_and_get_contents():
    diary = Diary("This is Will's secret diary!")
    secret_diary = SecretDiary(diary)
    secret_diary.unlock()
    assert secret_diary.read() == "This is Will's secret diary!"

def test_unlock_diary_then_lock():
    diary = Diary("This is Will's secret diary!")
    secret_diary = SecretDiary(diary)
    secret_diary.unlock()
    secret_diary.lock()
    with pytest.raises(Exception) as err:
        secret_diary.read()
    err_msg = str(err.value)
    assert err_msg == "Go away!"



