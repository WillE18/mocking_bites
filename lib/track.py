# File: lib/track.py

class Track:
    def __init__(self, title, artist):
        if not isinstance(title, str) or not isinstance(artist, str) or title.strip() == "" or artist.strip() == "":
            raise Exception("Track must contain valid Title and Artist")
        self.title = title.strip()
        self.artist = artist.strip()

    def matches(self, keyword):
        keyword = keyword.lower()
        return keyword in self.title.lower() or keyword in self.artist.lower()
