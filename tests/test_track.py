import pytest
from lib.track import *

def test_track_initialises_and_has_title_and_artist():
    track = Track("The Wild Ones", "Suede")
    assert track.title == "The Wild Ones"
    assert track.artist == "Suede"

def test_track_initialiser_empty_raises_exception():
    with pytest.raises(Exception) as err:
        Track()
    err_msg = str(err.value)
    assert err_msg == "Track.__init__() missing 2 required positional arguments: 'title' and 'artist'"

def test_track_no_title_and_artist_raises_exception():
    with pytest.raises(Exception) as err:
        Track("", "Muse")
    err_msg = str(err.value)
    assert err_msg == "Track must contain valid Title and Artist"

def test_track_title_and_no_artist_raises_exception():
    with pytest.raises(Exception) as err:
        Track("Feeling Good", "")
    err_msg = str(err.value)
    assert err_msg == "Track must contain valid Title and Artist"

def test_track_no_title_and_no_artist_raises_exception():
    with pytest.raises(Exception) as err:
        Track("", "")
    err_msg = str(err.value)
    assert err_msg == "Track must contain valid Title and Artist"

def test_track_whitespace_title_and_artist_raises_exception():
    with pytest.raises(Exception) as err:
        Track(" ", " ")
    err_msg = str(err.value)
    assert err_msg == "Track must contain valid Title and Artist"

def test_track_title_and_artist_strips_whitespace():
    track = Track("Fake Plastic Trees   ", "    Radiohead")
    assert track.title == "Fake Plastic Trees"
    assert track.artist == "Radiohead"

def test_track_keyword_matches_title():
    track = Track("Let Down", "Radiohead")
    assert track.matches("Let") == True

def test_track_keyword_matches_artist():
    track = Track("Let Down", "Radiohead")
    assert track.matches("Radiohead") == True

def test_track_keyword_matches_title_case_sensitive():
    track = Track("Let Down", "Radiohead")
    assert track.matches("let down") == True

def test_track_keyword_matches_artist_case_sensitive():
    track = Track("Let Down", "Radiohead")
    assert track.matches("radiohead") == True

def test_track_partial_keyword_matches_title():
    track = Track("Big Black Car", "Gregory Alan Isakov")
    assert track.matches("Black") == True

def test_track_partial_keyword_matches_artist():
    track = Track("Big Black Car", "Gregory Alan Isakov")
    assert track.matches("Gregory") == True

def test_track_title_or_artist_is_not_string_raises_exception():
    with pytest.raises(Exception) as err:
        Track(123, False)
    err_msg = str(err.value)
    assert err_msg == "Track must contain valid Title and Artist"
    