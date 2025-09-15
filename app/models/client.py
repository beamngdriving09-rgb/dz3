class User:
    def __init__(self, id, username, role):
        self.id = id
        self.username = username
        self.role = role  # 'reader', 'librarian', 'admin'

    def __repr__(self):
        return f"User({self.id}, {self.username}, {self.role})"


class Reader:
    def __init__(self, id, user_id, ticket_number, last_name, first_name, middle_name, 
                 birth_date, address, workplace_study, phone):
        self.id = id
        self.user_id = user_id
        self.ticket_number = ticket_number  # формат «ANNNN-YY»
        self.last_name = last_name
        self.first_name = first_name
        self.middle_name = middle_name
        self.birth_date = birth_date
        self.address = address
        self.workplace_study = workplace_study
        self.phone = phone

    def __repr__(self):
        return f"Reader({self.id}, {self.ticket_number}, {self.last_name} {self.first_name})"


class Book:
    def __init__(self, id, isbn, author, title, bbk, publisher, publication_place, 
                 publication_year, page_count, total_copies, available_copies):
        self.id = id
        self.isbn = isbn
        self.author = author
        self.title = title
        self.bbk = bbk  # библиотечно-библиографическая классификация
        self.publisher = publisher
        self.publication_place = publication_place
        self.publication_year = publication_year
        self.page_count = page_count
        self.total_copies = total_copies
        self.available_copies = available_copies

    def __repr__(self):
        return f"Book({self.id}, {self.isbn}, {self.title})"


class BookIssue:
    def __init__(self, id, reader_id, book_id, issue_date, return_date, expected_return_date):
        self.id = id
        self.reader_id = reader_id
        self.book_id = book_id
        self.issue_date = issue_date
        self.return_date = return_date
        self.expected_return_date = expected_return_date

    def __repr__(self):
        return f"BookIssue({self.id}, reader:{self.reader_id}, book:{self.book_id})"