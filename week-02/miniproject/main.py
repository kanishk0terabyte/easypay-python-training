

from exceptions import InvalidInputError, LibraryError
from library import Library


def get_valid_name(prompt):
    while True:
        try:
            name = input(prompt).strip()
            if not name or not name.replace(" ", "").isalpha():
                raise InvalidInputError("name must contain only letters and spaces")
            return name
        except InvalidInputError as e:
            print(f"error: {e}")


def get_non_empty(prompt):
    while True:
        try:
            val = input(prompt).strip()
            if not val:
                raise InvalidInputError("field cannot be empty")
            return val
        except InvalidInputError as e:
            print(f"error: {e}")
     


def get_positive_int(prompt):
    while True:
        try:
            val = int(input(prompt).strip())
            if val <= 0:
                raise InvalidInputError("number must be greater than zero")
            return val
        except (ValueError, InvalidInputError):
            print("Please enter a valid positive number")


def main():
    lib = Library()

    while True:

        print("1.add book")
        print("2.remove book")
        print("3.register member")
        print("4.issue book")
        print("5.return book")
        print("6.check avalable book")
        print("7.display all books")
        print("8.display all members")
        print("0.exit")

        choice = input("enter choice : ").strip()

        try:
            if choice == "1":
                bid = get_non_empty("book ID : ")
                title = get_non_empty("Title : ")
                author = get_valid_name("Author : ")
                copies = get_positive_int("total copies : ")
                lib.add_book(bid, title, author, copies)

            elif choice == "2":
                bid = get_non_empty("Book ID no. to remove: ")
                lib.remove_book(bid)

            elif choice == "3":
                mid = get_non_empty("Member ID : ")
                name = get_valid_name("Member Name: ")
                lib.register_member(mid, name)

            elif choice == "4":
                bid = get_non_empty("Book ID: ")
                mid = get_non_empty("Member ID: ")
                lib.issue_book(bid, mid)

            elif choice == "5":
                bid = get_non_empty("Book ID: ")
                mid = get_non_empty("Member ID: ")
                lib.return_book(bid, mid)

            elif choice == "6":
                bid = get_non_empty("Book ID: ")
                lib.check_availability(bid)

            elif choice == "7":
                lib.display_books()

            elif choice == "8":
                lib.display_members()

            elif choice == "0":
                print("thank you ")
                break

            else:
                print("invalid choice Select between 0 and 8.")

        except LibraryError as e:
            print(f"error: {e}")


if __name__ == "__main__":
    main()