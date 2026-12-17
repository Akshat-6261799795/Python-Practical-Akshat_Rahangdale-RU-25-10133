# OOP Library Management System
# Composition, Class Methods & Static Methods

from datetime import date, timedelta

class Book:
    def __init__(self, isbn, title, author):
        self.isbn = isbn
        self.title = title
        self.author = author
        self.available = True

    @staticmethod
    def validate_isbn(isbn):
        return isbn.isdigit() and len(isbn) == 13


class Member:
    def __init__(self, mid, name):
        self.mid = mid
        self.name = name
        self.borrowed = []
        self.fine = 0


class Library:
    loan_days = 14
    fine_per_day = 5

    def __init__(self):
        self.books = {}
        self.members = {}
        self.logs = []

    @classmethod
    def update_loan_days(cls, days):
        cls.loan_days = days

    def add_book(self, book):
        if book.isbn in self.books:
            print("Book already exists!")
        else:
            self.books[book.isbn] = book
            print("Book added successfully!")

    def add_member(self, member):
        self.members[member.mid] = member
        print("Member added successfully!")

    def search(self, key):
        for b in self.books.values():
            if key.lower() in b.title.lower() or key.lower() in b.author.lower():
                print(b.title, "-", b.author,
                      "| Available:", b.available)

    def issue(self, mid, isbn):
        if mid not in self.members:
            print("Member not found!")
        elif isbn not in self.books:
            print("Book not found!")
        else:
            m = self.members[mid]
            b = self.books[isbn]

            if not b.available:
                print("Book is unavailable!")
            elif len(m.borrowed) >= 3:
                print("Borrowing limit reached!")
            else:
                b.available = False
                due = date.today() + timedelta(days=self.loan_days)
                m.borrowed.append((b, due))
                self.logs.append("Issued: " + b.title)
                print("Book issued successfully!")
                print("Due Date:", due)

    def return_book(self, mid, isbn):
        if mid not in self.members:
            print("Member not found!")
            return

        m = self.members[mid]

        for item in m.borrowed:
            b, due = item
            if b.isbn == isbn:
                days = (date.today() - due).days
                fine = max(0, days) * self.fine_per_day
                m.fine += fine
                b.available = True
                m.borrowed.remove(item)
                self.logs.append("Returned: " + b.title)
                print("Book returned successfully!")
                print("Late Fine:", fine)
                return

        print("Book not borrowed by this member!")


# Main Program
lib = Library()

while True:
    print("\n--- LIBRARY MENU ---")
    print("1. Add Book")
    print("2. Add Member")
    print("3. Search Book")
    print("4. Issue Book")
    print("5. Return Book")
    print("6. Show Transactions")
    print("7. Update Loan Days")
    print("8. Exit")

    ch = input("Enter choice: ")

    if ch == '1':
        isbn = input("Enter 13-digit ISBN: ")
        if Book.validate_isbn(isbn):
            title = input("Enter title: ")
            author = input("Enter author: ")
            lib.add_book(Book(isbn, title, author))
        else:
            print("Invalid ISBN!")

    elif ch == '2':
        mid = input("Enter member ID: ")
        name = input("Enter name: ")
        if mid not in lib.members:
            lib.add_member(Member(mid, name))
        else:
            print("Member already exists!")

    elif ch == '3':
        key = input("Enter title or author: ")
        lib.search(key)

    elif ch == '4':
        mid = input("Enter member ID: ")
        isbn = input("Enter ISBN: ")
        lib.issue(mid, isbn)

    elif ch == '5':
        mid = input("Enter member ID: ")
        isbn = input("Enter ISBN: ")
        lib.return_book(mid, isbn)

    elif ch == '6':
        print("Transaction History:", lib.logs)

    elif ch == '7':
        d = int(input("Enter loan days: "))
        if d > 0:
            Library.update_loan_days(d)
            print("Loan period updated!")
        else:
            print("Invalid days!")

    elif ch == '8':
        print("Thank you for using Library!")
        break

    else:
        print("Invalid choice!")


# Sample Output 1:
# --- LIBRARY MENU ---
# Enter choice: 1
# Enter 13-digit ISBN: 1234567890123
# Enter title: Python Programming
# Enter author: John
# Book added successfully!
#
# Enter choice: 2
# Enter member ID: M101
# Enter name: Aman
# Member added successfully!
#
# Enter choice: 4
# Enter member ID: M101
# Enter ISBN: 1234567890123
# Book issued successfully!
# Due Date: 2026-12-31
#
# Enter choice: 6
# Transaction History: ['Issued: Python Programming']
#
# Enter choice: 8
# Thank you for using Library!


# Sample Output 2:
# --- LIBRARY MENU ---
# Enter choice: 4
# Enter member ID: M101
# Enter ISBN: 1234567890123
# Book is unavailable!
#
# Enter choice: 5
# Enter member ID: M101
# Enter ISBN: 1234567890123
# Book returned successfully!
# Late Fine: 0
#
# Enter choice: 3
# Enter title or author: Python
# Python Programming - John | Available: True
#
# Enter choice: 6
# Transaction History: ['Issued: Python Programming',
# 'Returned: Python Programming']
#
# Enter choice: 8
# Thank you for using Library!
