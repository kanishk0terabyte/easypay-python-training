class LibraryError(Exception):
   
    pass


class InvalidInputError(LibraryError):
   
    pass


class DuplicateEntryError(LibraryError):
    
    pass


class BookNotFoundError(LibraryError):
  
    pass


class MemberNotFoundError(LibraryError):
    
    pass


class BookNotAvailableError(LibraryError):
    
    pass
