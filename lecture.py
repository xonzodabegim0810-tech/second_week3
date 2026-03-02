class Song:
    def __init__(self, title, artist):
        self.title = title
        self.artist = artist

    def __repr__(self):
        return f"Song('{self.title}', '{self.artist}')"
    def __eq__(self, other):
        return self.title == other.title and self.artist == other.artist
class Playlist:
    def __init__(self, name: str):
        self.name = name
        self._songs= []
    def __repr__(self):
        return f"playlist('{self.name}', '{len(self._songs)} songs')"
    def __add__(self, song):
        self._songs.append(song)
    def __len__(self):
        return len(self._songs)
    def __getitem__(self, index):
        if not isinstance(index, int):
            if index < -len(self._songs) or index >= len(self._songs):
                raise IndexError("song index out of range")
            return self._songs[index]
        elif isinstance(index, slice):
            
        


        

        
        