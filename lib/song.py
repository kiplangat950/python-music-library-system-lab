class Song:
    count = 0
    artists = []
    genres = []
    genre_count = {}
    artists_count = {}

    def __init__(self, name, artist, genre):
        self.title = name
        self.artist = artist
        self.genre = genre


        Song.add_song_to_count()
        Song.add_to_genres(genre)
        Song.add_to_artists(artist)
        Song.add_to_genre_count(genre)
        Song.add_to_artists_count(artist)


        Song.count += 1

        if artist not in Song.artists:
            Song.artists.append(artist)
        if genre not in Song.genres:
            Song.genres.append(genre)

        
        Song.genre_count[genre] = Song.genre_count.get(genre, 0) + 1
        Song.artists_count[artist] = Song.artists_count.get(artist, 0) + 1

    def __repr__(self):
        return f"Song(name={self.title!r}, artist={self.artist!r}, genre={self.genre!r})"

    def __str__(self):
        return f"{self.title} by {self.artist} ({self.genre})"

    @classmethod
    def create(cls, name, artist, genre):
        return cls(name, artist, genre)


    
