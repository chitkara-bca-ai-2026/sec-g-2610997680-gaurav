# Library Book & Category Manager

books = [ ("Data Structures and Algorithms", "Michael Goodrich", "2013", "Programming"),
    ("Python Crash Course", "Eric Matthes", "2019", "Programming"),
    ("Automate the Boring Stuff with Al Sweigart", "Al Sweigart", "2020", "Software Engineering"),
    ("Clean Code", "Robert C. Martin", "2008", "Software Engineering"),]


library_categories = set()

for book in books:
    library_categories.add(book[3])

student_wishlist = {
    "AI",
    "Cloud Computing",
    "Robotics",
    "Cybersecurity",
}

while True:
    print("\n== LIBRARY BOOK & CATEGORY MANAGER ==")
    print("1. View Cataloged Books")
    print("2. Add New Book Record")
    print("3. View Unique Library Categories")
    print("4. Add Category to Student Wishlist")
    print("5. Run Category Gap Analysis")
    print("6. Exit")

    choice = input("\nEnter your choice (1-6): ").strip()

    if choice == "1":
        print("\n--- Cataloged Books ---")

        if len(books) == 0:
            print("No books have been cataloged.")
        else:
            for book in books:
                title, author, year, category = book
                print(f"Title: {title} | Author: {author} | "
                      f"Year: {year} | Category: {category}"
                )

            print(f"Total books: {len(books)}")

    elif choice == "2":
        print("\n--- Add New Book Record ---")
        title = input("Enter book title: ").strip()
        author = input("Enter author name: ").strip()
        year = input("Enter publication year: ").strip()
        category = input("Enter category/genre: ").strip()

        if title == "" or author == "" or year == "" or category == "":
            print("Error: All fields are required. Book was not added.")
        else:
            new_book = (title, author, year, category)
            books.append(new_book)

            library_categories.add(category)

            print(f'\n[SUCCESS] "{title}" added to the catalog.')
            print(f'[INFO] Category set updated with: "{category}"')

    elif choice == "3":
        print("\n--- Unique Categories Available in Library (Set) ---")

        if len(library_categories) == 0:
            print("No categories are currently in the library.")
        else:
    
            for category in sorted(library_categories):
                print(f"- {category}")

        print(f"Total unique genres: {len(library_categories)}")

    elif choice == "4":
        print("\n--- Add to Student Wishlist ---")
        requested_category = input("Enter requested genre: ").strip()

        if requested_category == "":
            print("Error: The requested genre cannot be empty.")
        elif requested_category in student_wishlist:
            print(f'"{requested_category}" is already in the student wishlist.')
        else:
            student_wishlist.add(requested_category)
            print(f'[SUCCESS] "{requested_category}" added to student wishlist.')

    elif choice == "5":
        print("\n= CATEGORY GAP ANALYSIS =")

        print("\nLibrary Holdings (Set):")
        print(sorted(library_categories))

        print("\nStudent Wishlist (Set):")
        print(sorted(student_wishlist))

        intersection = library_categories & student_wishlist

        difference = student_wishlist - library_categories

        union = library_categories | student_wishlist

        print("\n1. Already in Stock (Intersection):")
        print(sorted(intersection) if intersection else "None")

        print("\n2. Purchase Order Needed (Difference):")
        if difference:
            print(sorted(difference))
        else:
            print("None — all requested categories are available.")

        print("\n3. Full Combined Genre Coverage (Union):")
        print(sorted(union))

    elif choice == "6":
        print("\nThank you for using the Library Manager. Goodbye!")
        break

    else:
        print("Invalid choice. Please enter a number from 1 to 6.")