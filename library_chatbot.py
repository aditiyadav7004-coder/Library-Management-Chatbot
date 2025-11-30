# ---------------- LIBRARY MANAGEMENT CHATBOT ---------------- #
# Author: Aditi Yadav and Kumari Somya
# GitHub Project Ready

class Library:
    def _init_(self):
        self.books = []  # store books as dictionary items

    def add_book(self, title, author):
        self.books.append({"title": title, "author": author, "available": True})
        print(f"📗 Book '{title}' added successfully!")

    def show_books(self):
        if not self.books:
            print("❗ No books available in the library.")
            return
        print("\n📚 Available Books:")
        for idx, book in enumerate(self.books):
            status = "Available" if book["available"] else "Borrowed"
            print(f"{idx + 1}. {book['title']} by {book['author']} - {status}")
        print()

    def borrow_book(self, title):
        for book in self.books:
            if book["title"].lower() == title.lower() and book["available"]:
                book["available"] = False
                print(f"👍 You borrowed '{title}'. Happy reading!")
                return
        print(f"❌ Book '{title}' is not available or does not exist.")

    def return_book(self, title):
        for book in self.books:
            if book["title"].lower() == title.lower():
                if not book["available"]:
                    book["available"] = True
                    print(f"✔ You returned '{title}'. Thank you!")
                    return
                else:
                    print("❗ This book was not borrowed.")
                    return
        print(f"❌ Book '{title}' not found in library records.")

    def search_book(self, name):
        results = [b for b in self.books if name.lower() in b["title"].lower()]
        if results:
            print("\n🔎 Search Results:")
            for b in results:
                print(f"{b['title']} by {b['author']}")
        else:
            print("❌ No matching book found.")


def chatbot():
    library = Library()
    print("🤖 Welcome to the Library Management Chatbot!")
    print("Type 'help' to see commands.\n")

    while True:
        command = input(">> Enter command: ").lower()

        if command == "help":
            print("""
Available Commands:
  add           - Add a new book
  show          - Show all books
  borrow        - Borrow a book
  return        - Return a borrowed book
  search        - Search book by name
  exit          - Exit the chatbot
""")

        elif command == "add":
            title = input("Enter book title: ")
            author = input("Enter book author: ")
            library.add_book(title, author)

        elif command == "show":
            library.show_books()

        elif command == "borrow":
            title = input("Enter book title to borrow: ")
            library.borrow_book(title)

        elif command == "return":
            title = input("Enter book title to return: ")
            library.return_book(title)

        elif command == "search":
            name = input("Enter book title keyword: ")
            library.search_book(name)

        elif command == "exit":
            print("👋 Goodbye! Thanks for using Library Chatbot.")
            break

        else:
            print("❌ Unknown command. Type 'help' for commands.")


if __name__ == "_main_":
    chatbot()