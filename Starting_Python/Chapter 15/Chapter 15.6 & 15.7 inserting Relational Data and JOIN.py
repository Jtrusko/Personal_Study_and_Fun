#SQL Code - Music_industry

# select Album.ID, Artist.name from Album join Artist on Album.artist_id = Artist.id

# select Album.ID, Album.artist_id, Artist.id, Artist.Name from Album join Artist on Album.artist_id = Artist.id

# Select Track.title, Genre.name from Track join Genre on Track.genre_id = Genre.id

# Select Track.title, Track.genre_id, Genre.Id, Genre.name from Track join Genre

# Select Track.title, Artist.name, Album.title, Genre.name from
# Track join Genre join Album join Artist on Track.genre_id = Genre.id
# and Track.album_id = Album.id and Album.artist_id = Artist.id