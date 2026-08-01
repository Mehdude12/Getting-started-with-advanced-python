import random
books = ["The tonkin three", "Mystery of a face",
         "Goblet of fire", "Famous five", "Goosebumps"]
quantity_of_books = [4, 2, 0, 6, 1]
all_books = {book: quantity for book, quantity in zip(
    books, quantity_of_books)}
availible_books = {book: quantity for book, quantity in zip(
    books, quantity_of_books) if quantity != 0}
print(f"Availible books: {availible_books}\n")
print(f"All books: {books}")
issue_book = input("Do you wanna issue a book? (y/n): ").lower()
if issue_book == "y":
    issued_book = input(
        f"Please enter the name of the book You want to issue from the following books {availible_books}: ")
    if issued_book in availible_books:
        availible_books[issued_book] = availible_books[issued_book] - 1
        print(
            f"Ok thank you for choosing Totally not a sketchy library and please remember that if you don't return it within a week we can charge you your order number is {random.randint(100000, 999999)}")
    else:
        again = input(
            f"Sorry {issued_book} is not in stock right now. Would you like to try again? y/n: ").lower()
        while again == "y":
            issue_book = input("Do you wanna issue a book? (y/n): ").lower()
            if issue_book == "y":
                issued_book = input(
                    f"Please enter the name of the book You want to issue from the following books {availible_books}: ")
                if issued_book in availible_books:
                    availible_books[issued_book] = availible_books[issued_book] - 1
                    print(
                        f"Ok thank you for choosing Totally not a sketchy library and please remember that if you don't return it within a week we can charge you your order number is {random.randint(100000, 999999)}")
                else:
                    again = input(
                        f"Sorry {issued_book} is not in stock right now. Would you like to try again? y/n: ").lower()

return_book_again = True
while return_book_again == True:
    return_book = input("Would you like to return a book? y/n: ")
    if return_book == "y":
        returned_book = input(
            f"Which book would you like to return {books}: ")
        all_books[returned_book] = all_books[returned_book] + 1
        availible_books = {book: quantity for book, quantity in zip(
            books, quantity_of_books) if quantity != 0}
        print(
            f"Thank you for choosing totally not a sketchy library and please come again.\nAvailible books: {availible_books}")
