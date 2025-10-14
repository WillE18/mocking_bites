from lib.music_library import *
from lib.track import *

def test_multiple_tracks_get_added_to_library():
    library = MusicLibrary()
    track1 = Track("Plug In Baby", "Muse")
    track2 = Track("Motorcycle Emptiness", "Manic Street Preachers")
    track3 = Track("Slow Jam", "Pulp")
    library.add(track1)
    library.add(track2)
    library.add(track3)
    assert library.get_tracks() == [track1, track2, track3]

def test_search_invalid_keyword_returns_none():
    library = MusicLibrary()
    track1 = Track("Plug In Baby", "Muse")
    track2 = Track("Motorcycle Emptiness", "Manic Street Preachers")
    track3 = Track("Slow Jam", "Pulp")
    library.add(track1)
    library.add(track2)
    library.add(track3)
    assert library.search("Book") == None

def test_search_valid_title_keyword_returns_single_track():
    library = MusicLibrary()
    track1 = Track("Plug In Baby", "Muse")
    track2 = Track("Motorcycle Emptiness", "Manic Street Preachers")
    track3 = Track("Slow Jam", "Pulp")
    library.add(track1)
    library.add(track2)
    library.add(track3)
    assert library.search("Jam") == [track3]

def test_search_valid_artist_keyword_returns_multiple_tracks():
    library = MusicLibrary()
    track1 = Track("Feeling Good", "Muse")
    track2 = Track("Resistance", "Muse")
    track3 = Track("Feeling Called Love", "Pulp")
    library.add(track1)
    library.add(track2)
    library.add(track3)
    assert library.search("Muse") == [track1, track2]

def test_search_valid_title_keyword_case_sensitive():
    library = MusicLibrary()
    track1 = Track("Feeling Good", "Muse")
    track2 = Track("You Love Us", "Manic Street Preachers")
    track3 = Track("Feeling Called Love", "Pulp")
    library.add(track1)
    library.add(track2)
    library.add(track3)
    assert library.search("love") == [track2, track3]

def test_search_partial_keyword_across_title_and_artist():
    library = MusicLibrary()
    track1 = Track(title="Radio Gaga", artist="Queen")
    track2 = Track("Vanish Into You", "Lady Gaga")
    track3 = Track("It Must Be Love", "Madness")
    library.add(track1)
    library.add(track2)
    library.add(track3)
    assert library.search("Gaga") == [track1, track2]