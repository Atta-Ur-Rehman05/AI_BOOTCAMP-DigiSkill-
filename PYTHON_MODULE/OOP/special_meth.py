# special method in python:
# these are also known as dunder methods (double underscore methods) or magic methods. 
# They are predefined methods in Python that have special meaning and are used to define 
# the behavior of objects in certain situations.


class playlist:
    def __init__(self, name, songs):
        self.name = name
        self.songs = songs

    def __len__(self):
        return len(self.songs)

    def __str__(self):
        return f"Playlist: {self.name}, Songs: {', '.join(self.songs)}"



class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author

    def __str__(self):
        return f"Book: {self.title}, by Author: {self.author}"



if __name__ == "__main__":
    my_playlist = playlist("My Favorite Songs", ["Song 1", "Song 2", "Song 3"])
    print(len(my_playlist))  # Output: 3
    print(my_playlist)       # Output: Playlist: My Favorite Songs, Songs: Song 1, Song 2, Song 3

    my_book = Book("The Great Gatsby", "F. Scott Fitzgerald")
    print(my_book)           # Output: Book: The Great Gatsby, by Author: F. Scott Fitzgerald

    