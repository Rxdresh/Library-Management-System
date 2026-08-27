print("LIBRARY MANAGEMENT SYSTEM\n")
print("1. Add a book")
print("2. Add multiple books")
print("3. Display all books")
print("4. Search for a book")
print("5. Exit")

file_name=input("Enter the name of the text file: ")
with open(file_name + ".txt", "a+") as file:
    while True:
        choice = input("Enter your choice: ")
        if choice == "1":
            book_name = input("Enter the name of the book: ")
            file.write(book_name + "\n")
            print("Book added successfully!")
        elif choice == "2":
            num_books = int(input("Enter the number of books to add: "))
            books = []
            for i in range(num_books):
                book_name = input("Enter the name of the book: ")
                books.append(book_name)
            file.writelines(book + "\n" for book in books)
            print("Books added successfully!")
        elif choice == "3":
            file.seek(0)
            books = file.readlines()
            if len(books) == 0:
                print("No books found.")
            else:
                print("Books in the library:")
                for book in books:
                    print(book.strip())
        elif choice == "4":
            search_name = input("Enter the name of the book to search: ")
            file.seek(0)
            books = file.readlines()
            found = False
            for book in books:
                if search_name.lower() in book.lower():
                    print("Book found:", book.strip())
                    found = True
                    break
            if not found:
                print("Book not found.")
        elif choice == "5":
            print("Exiting the program.")
            break