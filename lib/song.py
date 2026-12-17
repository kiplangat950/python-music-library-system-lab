class Song:
  

    def __init__(self, name, artist, genre):
            self.title = name
            self.artist = artist
            self.genre = genre
            Song.song_count += 1

    def __str__(self):
            return f"{self.title} by {self.artist} ({self.genre})"
    

    @classmethod
    def create(cls, name, artist, genre):
            return cls(name, artist, genre)

    
