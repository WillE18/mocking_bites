from lib.diary import *

def test_check_contents_initialised():
    diary = Diary("Dear Diary, I am will.")
    assert diary.contents == "Dear Diary, I am will."

def test_check_diary_initially_locked():
    diary = Diary("Dear Diary, I am will.")
    assert diary.locked == True

def test_read_diary():
    diary = Diary("This is Will's diary.")
    assert diary.read() == "This is Will's diary."