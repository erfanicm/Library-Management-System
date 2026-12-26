# Library-Management-System-with-Python

# Library Management System

This application is a desktop-based Library Management System developed using Python and Tkinter. It provides a simple graphical interface for managing library users, books, and borrowing activities. The application uses SQLite to store and manage user and book information, allowing librarians to register members, add new books, search for users, manage book loans and returns, and view a list of currently borrowed books.

## Features

- Register new library members with their personal information.
- Collect first name and last name.
- Store users' National ID numbers.
- Collect email addresses and mobile phone numbers.
- Enter and store users' residential addresses.
- Select the user's gender using radio buttons.
- Automatically record membership registration dates.
- Validate required fields and prevent incomplete registrations.
- Validate National ID length.
- Check that first and last names start with uppercase letters.
- Prevent duplicate registrations by checking National IDs, email addresses, and mobile phone numbers.
- Search for registered users using their National ID.
- Display complete user information, including membership details.
- Add new books with their titles, subjects, authors, publication years, and shelf addresses.
- Validate book information before saving it to the database.
- Assign a unique serial number to each book automatically.
- Manage book borrowing and returning operations.
- Verify that the borrower is a registered library member.
- Prevent users from borrowing multiple books simultaneously.
- Prevent books from being borrowed by more than one user at the same time.
- Automatically record the borrowing date.
- Calculate the book return deadline (14 days after borrowing).
- Verify book and borrower information when returning books.
- Display a list of currently borrowed books, including book details, borrower information, and due dates.
- Show success and error messages using Tkinter message boxes.
- Automatically clear input fields after successful operations.
- Display the current date and time in the application interface.

## Built With

- Python
- Tkinter
- SQLite3
- datetime
- timedelta

## Screenshot of the Application Interface

<!-- Add your application screenshot here -->

<img src="Screenshots/Screenshot.png" width="700">

## Installation

First, clone the repository:

```bash
git clone https://github.com/erfanicm/Library-Management-System.git
```

Go to the project folder:

```bash
cd Library-Management-System
```

Make sure Python is installed on your system.

No additional third-party libraries are required because the application uses Python's built-in modules.

## Run

Start the application with:

```bash
python app.py
```

## How to Use

### Register a New Library Member

1. Run the application.
2. Click on the **Add New User** button in the sidebar.
3. Enter the user's first name, last name, National ID, email address, mobile number, and address.
4. Select the user's gender.
5. Click the **Add New User** button.
6. If the entered information passes validation, the user's information will be saved in the database.

### Search for a User

1. Click on the **Search User** button.
2. Enter the user's National ID.
3. Click the **Search** button.
4. If the user exists, their personal and membership information will be displayed.

### Add a New Book

1. Click on the **Add New Book** button.
2. Enter the book title, subject, author, publication year, and shelf address.
3. Click the **Add Book** button.
4. The book will be stored in the database with an automatically generated serial number.

### Borrow a Book

1. Click on the **Book Management** button.
2. In the book lending section, enter the book's serial number.
3. Enter the borrower's National ID.
4. Click the **Submit** button.
5. The system checks whether the book and borrower exist and whether both are available for a new loan.
6. If all conditions are satisfied, the borrowing information will be saved.
7. The system automatically records the borrowing date and calculates the return deadline (14 days later).

### Return a Book

1. Go to the **Book Management** section.
2. In the book return section, enter the book's serial number.
3. Enter the borrower's National ID.
4. Click the **Submit** button.
5. The system verifies that the specified book belongs to the borrower's active loan.
6. If the information is correct, the book will be marked as available again.

### View Borrowed Books

1. Click on the **Borrowed Books** button.
2. The application displays a list of all currently borrowed books.
3. The displayed information includes:
   - Book serial number.
   - Book title.
   - Borrower's full name.
   - Borrower's mobile number.
   - Book return deadline.

## Database

The application automatically creates an SQLite database named `database.db` if it does not already exist.

It uses two main tables:

### Users Table

Stores library members' information, including:

- User ID
- National ID
- First Name
- Last Name
- Email
- Mobile Number
- Address
- Gender
- Currently Borrowed Book
- Membership Date

### Books Table

Stores book information and borrowing details, including:

- Book Serial Number
- Book Name
- Subject
- Publication Year
- Author
- Borrower's National ID
- Shelf Address
- Borrowing Date
- Return Deadline

## Project Structure

```text
Library-Management-System/
│
├── app.py
├── database.db
├── Screenshots/
│   └── Screenshot.png
│
└── README.md
```

## Contact

**Erfan**

- GitHub: [@erfanicm](https://github.com/erfanicm)
- Email: [erfanicmohamadi@gmail.com](mailto:erfanicmohamadi@gmail.com)
