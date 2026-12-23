import json

from exceptions import (
    BookNotAvailableError,
    BookNotFoundError,
    DuplicateEntryError,
    MemberNotFoundError,
)


class Book:
    def __init__(self, book_id, title, author, total_copies, available_copies=None):
        self.book_id = book_id.upper()
        self.title = title
        self.author = author
        self.total_copies = total_copies
        self.available_copies = total_copies if available_copies is None else available_copies

    def to_dict(self):
        return {
            "book_id": self.book_id,
            "title": self.title,
            "author": self.author,
            "total_copies": self.total_copies,
            "available_copies": self.available_copies,
        }


class Member:
    def __init__(self, member_id, name, issued_books=None):
        self.member_id = member_id.upper()
        self.name = name
        self.issued_books = issued_books if issued_books else []

    def to_dict(self):
        return {
            "member_id": self.member_id,
            "name": self.name,
            "issued_books": self.issued_books,
        }


class Library:
    def __init__(self, filename="library_data.json"):
        self.filename = filename
        self.books = {}
        self.members = {}
        self.load_data()

    def load_data(self):
        try:
            with open(self.filename, "r") as f:
                data = json.load(f)
        except FileNotFoundError as e:
            print("error : ",e)
            return
        
        for b in data.get("books", []):
            book = Book(b["book_id"], b["title"], b["author"], b["total_copies"], b["available_copies"])
            self.books[book.book_id] = book


        for m in data.get("members", []):
            member = Member(m["member_id"], m["name"], m.get("issued_books", []))
            self.members[member.member_id] = member

    def save_data(self):
        data = {
            "books" : [b.to_dict() for b in self.books.values()],
            "members" : [m.to_dict() for m in self.members.values()],
        }
        with open(self.filename, "w") as f:
            json.dump(data, f, indent=2)


    def add_book(self, book_id, title, author, copies):
        book_id = book_id.upper()
        if book_id in self.books:
            raise DuplicateEntryError(f"Book ID '{book_id}' already exists")
        self.books[book_id] = Book(book_id, title, author, copies)
        self.save_data()
        

    def remove_book(self, book_id):
        book_id = book_id.upper()
        if book_id not in self.books:
            raise BookNotFoundError(f"Book '{book_id}' not found")
        book = self.books[book_id]
        if book.available_copies < book.total_copies:
            raise BookNotAvailableError("Cannot remove: some copies are still issued")
        del self.books[book_id]
        self.save_data()
        

    def register_member(self, member_id, name):
        member_id = member_id.upper()
        if member_id in self.members:
            raise DuplicateEntryError(f"Member ID '{member_id}' already exists")
        self.members[member_id] = Member(member_id, name)
        self.save_data()

        
    def issue_book(self, book_id, member_id):
        book_id = book_id.upper()
        member_id = member_id.upper()

        if book_id not in self.books:
            raise BookNotFoundError(f"Book '{book_id}' not found")
        if member_id not in self.members:
            raise MemberNotFoundError(f"Member '{member_id}' not found")

        book = self.books[book_id]
        member = self.members[member_id]

        if book.available_copies <= 0:
            raise BookNotAvailableError(f"'{book.title}' is out of stock")
        if book_id in member.issued_books:
            raise BookNotAvailableError(f"Member '{member.name}' already has this book")

        book.available_copies -= 1
        member.issued_books.append(book_id)
        self.save_data()
        print("Book issued")

    def return_book(self, book_id, member_id):
        book_id = book_id.upper()
        member_id = member_id.upper()

        if book_id not in self.books:
            raise BookNotFoundError(f"Book '{book_id}' not found ")
        if member_id not in self.members:
            raise MemberNotFoundError(f"Member '{member_id}' not found")

        book = self.books[book_id]
        member = self.members[member_id]

        if book_id not in member.issued_books:
            raise BookNotAvailableError(f"member {member.name} did not issue {book_id}")

        member.issued_books.remove(book_id)

        book.available_copies += 1
        
        self.save_data()
        print("Book returned")

    def check_availability(self, book_id):
        book_id = book_id.upper()
        if book_id not in self.books:
            raise BookNotFoundError(f"Book '{book_id}' not found")
        b = self.books[book_id]
        status = "Available" if b.available_copies > 0 else "Out of Stock"
        print(f"{b.book_id} | {b.title} -> {status} ({b.available_copies}/{b.total_copies})")

    def display_books(self):
        if not self.books:
            print("No books found")
            return
        print("\nall Books ")
        for b in self.books.values():
            print(f"{b.book_id}  {b.title} by {b.author}  Available : {b.available_copies}/{b.total_copies}")

    def display_members(self):
        if not self.members:
            print("no members found")
            return
        print("\nall members")
        for m in self.members.values():
            books_str = ", ".join(m.issued_books) if m.issued_books else "None"
            print(f"{m.member_id}  {m.name}  issued Books: {books_str}")