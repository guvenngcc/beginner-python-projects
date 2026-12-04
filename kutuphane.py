# Project 6: Mini Library Management System
# Practice dictionaries, sets, loops, and string methods.

# Library dictionary:

# library = {
#     "Python101": "Available",
#     "DataScience": "Available",
#     "Algorithms": "Available"
# }
# Menu options:

# 1 - Add Book
# 2 - Borrow Book
# 3 - Return Book
# 4 - View All Books
# 5 - Exit
# Features:

# Add new book (Available)
# Borrow → Borrowed
# Return → Available
# Show all books + statistics
# Exit
# 👉 Extra:

# Make book names case-insensitive (lower()).
# Track borrowed books in a set.
# Prevent adding duplicate books.

# Project 6: Mini Library Management System

# Project 6: Mini Library Management System

# Library dictionary
library = {
    "python101": "Available",
    "datascience": "Available",
    "algorithms": "Available"
}

# Set to track borrowed books
borrowed_books = set()


# Show books when program starts
print("\n===== WELCOME TO THE LIBRARY =====")
print("\n===== CURRENT BOOKS =====")

for book, status in library.items():
    print(book, "-", status)


# Main menu
while True:

    print("\n===== LIBRARY MANAGEMENT SYSTEM =====")
    print("1 - Add Book")
    print("2 - Borrow Book")
    print("3 - Return Book")
    print("4 - View All Books")
    print("5 - Exit")

    choice = input("Choose an option: ")

    # 1 - Add Book
    if choice == "1":

        book = input("Enter book name: ").strip().lower()

        if book in library:
            print("This book already exists!")

        else:
            library[book] = "Available"
            print("Book added successfully!")

    # 2 - Borrow Book
    elif choice == "2":

        book = input("Enter book name: ").strip().lower()

        if book in library:

            if library[book] == "Available":
                library[book] = "Borrowed"
                borrowed_books.add(book)

                print("Book borrowed successfully!")

            else:
                print("Sorry, this book is already borrowed.")

        else:
            print("Book not found!")

    # 3 - Return Book
    elif choice == "3":

        book = input("Enter book name: ").strip().lower()

        if book in library:

            if library[book] == "Borrowed":
                library[book] = "Available"
                borrowed_books.remove(book)

                print("Book returned successfully!")

            else:
                print("This book was not borrowed.")

        else:
            print("Book not found!")

    # 4 - View All Books
    elif choice == "4":

        print("\n===== ALL BOOKS =====")

        total_books = 0
        borrowed_count = 0
        available_count = 0

        for book, status in library.items():

            print(book, "-", status)

            total_books = total_books + 1

            if status == "Borrowed":
                borrowed_count = borrowed_count + 1

            else:
                available_count = available_count + 1

        print("\n===== STATISTICS =====")
        print("Total books:", total_books)
        print("Borrowed books:", borrowed_count)
        print("Available books:", available_count)

        print("Borrowed books set:", borrowed_books)

    # 5 - Exit
    elif choice == "5":

        print("Goodbye!")
        break

    # Invalid choice
    else:
        print("Invalid choice! Please choose 1-5.")
