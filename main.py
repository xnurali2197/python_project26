class Book:
    def __init__(self, title, pages):
        self.title = title
        self.pages = pages

    def __len__(self):
        return self.pages

class Bookshelf:
    def __init__(self):
        self.books = []

    def add_book(self, book):
        self.books.append(book)

    def __len__(self):
        return len(self.books)

    def __getitem__(self, index):
        return self.books[index]

class Library:
    def __init__(self):
        self.bookshelves = []

    def add_bookshelf(self, bookshelf):
        self.bookshelves.append(bookshelf)

    def __len__(self):
        return len(self.bookshelves)

    def __getitem__(self, index):
        return self.bookshelves[index]

book1 = Book("Book1", 200)
book2 = Book("Book2", 300)
book3 = Book("Book3", 400)

bookshelf1 = Bookshelf()
bookshelf1.add_book(book1)
bookshelf1.add_book(book2)

bookshelf2 = Bookshelf()
bookshelf2.add_book(book3)

library = Library()
library.add_bookshelf(bookshelf1)
library.add_bookshelf(bookshelf2)

print(len(book1))
print(len(bookshelf1))
print(len(library))

print(len(library[0]))
print(len(library[1]))

for book in library[0].books:
    print(len(book))

for book in library[1].books:
    print(len(book))