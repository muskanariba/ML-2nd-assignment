books = []
issued = []

while True:

    print("\n1 Add Book")
    print("2 Issue Book")
    print("3 Return Book")
    print("4 Search Book")
    print("5 Report")
    print("6 Exit")

    choice = input("Enter Choice: ")

    # Add Book
    if choice == "1":

        name = input("Book Name: ")
        author = input("Author Name: ")

        books.append({
            "name": name,
            "author": author
        })

        print("Book Added")

    # Issue Book
    elif choice == "2":

        student = input("Student Name: ")
        book = input("Book Name: ")

        issued.append(book)

        print("Book Issued to", student)

    # Return Book
    elif choice == "3":

        book = input("Book Name: ")

        if book in issued:

            issued.remove(book)

            print("Book Returned")

    # Search Book
    elif choice == "4":

        search = input("Book Name: ")

        for b in books:

            if b["name"] == search:

                print(b)

    # Report
    elif choice == "5":

        print("Total Books =", len(books))
        print("Issued Books =", len(issued))

    # Exit
    elif choice == "6":

        break