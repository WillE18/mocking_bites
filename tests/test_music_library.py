from lib.music_library import *
from unittest.mock import Mock

def test_initialise_empty_tracks():
    library = MusicLibrary()
    assert library.get_tracks() == []

def test_track_gets_added_to_library():
    mock_track = Mock()
    library = MusicLibrary()
    library.add(mock_track)
    assert library.get_tracks() == [mock_track]

def test_multiple_tracks_get_added_to_library():
    library = MusicLibrary()
    mock_track1 = Mock()
    mock_track2 = Mock()
    mock_track3 = Mock()
    library.add(mock_track1)
    library.add(mock_track2)
    library.add(mock_track3)
    assert library.get_tracks() == [mock_track1, mock_track2, mock_track3]

def test_search_invalid_keyword_returns_none():
    library = MusicLibrary()
    mock_track1 = Mock(title = "Plug In Baby", artist = "Muse")
    mock_track1.matches.return_value = False
    mock_track2 = Mock(title = "Motorcycle Emptiness", artist = "Manic Street Preachers")
    mock_track2.matches.return_value = False
    mock_track3 = Mock(title = "Slow Jam", artist = "Pulp")
    mock_track3.matches.return_value = False
    library.add(mock_track1)
    library.add(mock_track2)
    library.add(mock_track3)
    assert library.search("Book") == None

def test_search_valid_title_keyword_returns_single_track():
    library = MusicLibrary()
    mock_track1 = Mock(title = "Plug In Baby", artist = "Muse")
    mock_track1.matches.return_value = False
    mock_track2 = Mock(title = "Motorcycle Emptiness", artist = "Manic Street Preachers")
    mock_track2.matches.return_value = False
    mock_track3 = Mock(title = "Slow Jam", artist = "Pulp")
    mock_track3.matches.return_value = True
    library.add(mock_track1)
    library.add(mock_track2)
    library.add(mock_track3)
    assert library.search("Jam") == [mock_track3]

def test_search_valid_artist_keyword_returns_single_track():
    library = MusicLibrary()
    mock_track1 = Mock(title = "Plug In Baby", artist = "Muse")
    mock_track1.matches.return_value = True
    mock_track2 = Mock(title = "Motorcycle Emptiness", artist = "Manic Street Preachers")
    mock_track2.matches.return_value = False
    mock_track3 = Mock(title = "Slow Jam", artist = "Pulp")
    mock_track3.matches.return_value = False
    library.add(mock_track1)
    library.add(mock_track2)
    library.add(mock_track3)
    assert library.search("Muse") == [mock_track1]

def test_search_valid_title_keyword_returns_multiple_tracks():
    library = MusicLibrary()
    mock_track1 = Mock(title = "Feeling Good", artist = "Muse")
    mock_track1.matches.return_value = False
    mock_track2 = Mock(title = "You Love Us", artist = "Manic Street Preachers")
    mock_track2.matches.return_value = True
    mock_track3 = Mock(title = "Feeling Called Love", artist = "Pulp")
    mock_track3.matches.return_value = True
    library.add(mock_track1)
    library.add(mock_track2)
    library.add(mock_track3)
    assert library.search("Love") == [mock_track2, mock_track3]

def test_search_valid_artist_keyword_returns_multiple_tracks():
    library = MusicLibrary()
    mock_track1 = Mock(title = "Feeling Good", artist = "Muse")
    mock_track1.matches.return_value = True
    mock_track2 = Mock(title = "Resistance", artist = "Muse")
    mock_track2.matches.return_value = True
    mock_track3 = Mock(title = "Feeling Called Love", artist = "Pulp")
    mock_track3.matches.return_value = False
    library.add(mock_track1)
    library.add(mock_track2)
    library.add(mock_track3)
    assert library.search("Muse") == [mock_track1, mock_track2]

def test_search_valid_title_keyword_case_sensitive():
    library = MusicLibrary()
    mock_track1 = Mock(title = "Feeling Good", artist = "Muse")
    mock_track1.matches.return_value = False
    mock_track2 = Mock(title = "You Love Us", artist = "Manic Street Preachers")
    mock_track2.matches.return_value = True
    mock_track3 = Mock(title = "Feeling Called Love", artist = "Pulp")
    mock_track3.matches.return_value = True
    library.add(mock_track1)
    library.add(mock_track2)
    library.add(mock_track3)
    assert library.search("love") == [mock_track2, mock_track3]

def test_search_valid_artist_keyword_case_sensitive():
    library = MusicLibrary()
    mock_track1 = Mock(title = "Feeling Good", artist = "Muse")
    mock_track1.matches.return_value = True
    mock_track2 = Mock(title = "Resistance", artist = "Muse")
    mock_track2.matches.return_value = True
    mock_track3 = Mock(title = "Feeling Called Love", artist = "Pulp")
    mock_track3.matches.return_value = False
    library.add(mock_track1)
    library.add(mock_track2)
    library.add(mock_track3)
    assert library.search("MUSE") == [mock_track1, mock_track2]

def test_search_partial_keyword_across_title_and_artist():
    library = MusicLibrary()
    mock_track1 = Mock(title="Radio Gaga", artist="Queen")
    mock_track1.matches.return_value = True
    mock_track2 = Mock(title = "Vanish Into You", artist = "Lady Gaga")
    mock_track2.matches.return_value = True
    mock_track3 = Mock(title = "It Must Be Love", artist = "Madness")
    mock_track3.matches.return_value = False
    library.add(mock_track1)
    library.add(mock_track2)
    library.add(mock_track3)
    assert library.search("Gaga") == [mock_track1, mock_track2]