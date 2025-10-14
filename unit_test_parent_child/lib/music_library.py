from lib.track import *

class MusicLibrary:
    def __init__(self):
        self._tracks = []

    def get_tracks(self):
        return self._tracks

    def add(self, track):
        # if not isinstance(track, Track):
        #     print(type(track))
        #     raise TypeError("Track must be of type Track")
        #unsure how to deal with this currently because the mock track will not be of type Track
        self._tracks.append(track)

    def search(self, keyword):
        found_songs = [track for track in self._tracks if track.matches(keyword)]
        if found_songs == []:
            return None
        return found_songs
