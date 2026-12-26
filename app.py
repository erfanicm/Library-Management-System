# Import required modules
from tkinter import *
import sqlite3
from tkinter import messagebox
from datetime import timedelta , datetime

# Configure the main application window
app = Tk()
app.title("Library Management System")
app.state("zoomed")
app.resizable(width=False,height=False)

# Define the library name
library_name = "Tabriz Central Library"


# Connect to the database and initialize its settings
connection = sqlite3.connect('database.db')
cursor = connection.cursor()

# Create the users table
cursor.execute("CREATE TABLE IF NOT EXISTS users(id INTEGER PRIMARY KEY AUTOINCREMENT, national_id TEXT, first_name TEXT, last_name TEXT, email TEXT, mobile_number TEXT, address TEXT,gender INTEGER,book INTEGER,membership_date TEXT)")
connection.commit()

# Create the sidebar and navigation buttons
main_frame = Frame(app,width=300,bg="blue")
main_frame.pack(side="left",fill="y")
main_frame.pack_propagate(False)

Label(main_frame,text="Menu",bg="blue",font=("Arial",20)).pack(pady=30)

# Create the main content frame
content_frame = Frame(app)
content_frame.pack(side="right", fill="both", expand=True)

# Add a new user
def add_user():

    # Initialize input fields
    entrys = []

    # Clear the content frame
    for widget in content_frame.winfo_children():
        widget.destroy()

    # Create section headings and labels
    Label(content_frame,text="Add New User",font=("Arial",30)).pack()
    Label(content_frame,text="Please fill out the form below with the user's information:",font=("Arial",20)).pack(pady=50)

    # Create the form frame
    form_frame = Frame(content_frame)
    form_frame.pack(pady=50)

    # Create the form fields

    # First name field
    first_name_frame = Frame(form_frame)
    first_name_frame.pack(pady=10)
    Label(first_name_frame,text="First Name:",width=18,font=("Arial",18),anchor="w").pack(side="left")
    first_name = Entry(first_name_frame,font=("Arial",15))
    first_name.pack(side="left",padx=50)
    entrys.append(first_name)

    # Last name field
    last_name_frame = Frame(form_frame)
    last_name_frame.pack(pady=10)
    Label(last_name_frame,text="Last Name:",width=18,font=("Arial",18),anchor="w").pack(side="left")
    last_name = Entry(last_name_frame,font=("Arial",15))
    last_name.pack(side="left",padx=50)
    entrys.append(last_name)

    # National ID field
    national_id_frame = Frame(form_frame)
    national_id_frame.pack(pady=10)
    Label(national_id_frame,text="National ID:",width=18,font=("Arial",18),anchor="w").pack(side="left")
    national_id = Entry(national_id_frame,font=("Arial",15))     
    national_id.pack(side="left",padx=50)
    entrys.append(national_id)

    # Email address field
    email_frame = Frame(form_frame)
    email_frame.pack(pady=10)
    Label(email_frame,text="Email Address:",width=18,anchor="w",font=("Arial",18)).pack(side="left")
    email = Entry(email_frame,font=("Arial",15))
    email.pack(side="left",padx=50)
    entrys.append(email)

    # Mobile number field
    mobile_number_frame = Frame(form_frame)
    mobile_number_frame.pack(pady=10)
    Label(mobile_number_frame,anchor="w",text="Mobile Number:",width=18,font=("Arial",18)).pack(side="left")
    mobile_number = Entry(mobile_number_frame,font=("Arial",15))
    mobile_number.pack(side="left",padx=50)
    entrys.append(mobile_number)

    # Address field
    address_frame = Frame(form_frame)
    address_frame.pack(pady=10)
    Label(address_frame,text="Address:",width=18,font=("Arial",18),anchor="w").pack(side="left")
    address = Entry(address_frame,font=("Arial",15))
    address.pack(side="left",padx=50)
    entrys.append(address)


    # Gender selection
    gender_frame = Frame(form_frame)
    gender_frame.pack(pady=10)
    Label(gender_frame,anchor="w",text="Gender:",width=18,font=("Arial",18)).pack(side="left")
    gender = IntVar(value=1)
    male = Radiobutton(gender_frame,text="Male",variable=gender,value=1,font=("Arial",15))
    female = Radiobutton(gender_frame,text="Female",variable=gender,value=2,font=("Arial",15))
    male.pack(side="left",padx=45)
    female.pack(side="left",padx=45)


    def save_to_db():

        # Check for duplicate user information
        # National ID field
        cursor.execute("SELECT * FROM users WHERE national_id = ?",(national_id.get(),))
        n_id_result = cursor.fetchone()

        if n_id_result is not None:
            if national_id.get() == n_id_result[1]:
                messagebox.showerror("Registration Failed","This national ID is already registered.")
                return
            
        # Email address field
        cursor.execute("SELECT * FROM users WHERE email = ?",(email.get(),))
        email_result = cursor.fetchone()

        if email_result is not None:
            if email.get() == email_result[4]:
                messagebox.showerror("Registration Failed","This email address is already registered.")
                return

        
        cursor.execute("SELECT * FROM users WHERE mobile_number = ?",(mobile_number.get(),))
        mob_result = cursor.fetchone()

        if mob_result is not None:
            if mobile_number.get() == mob_result[5]:
                messagebox.showerror("Registration Failed","This mobile number is already registered.")
                return


        # Validate the entered information

        if address.get() == "" or mobile_number.get() == "" or email.get() == "" or national_id.get() == "":
            messagebox.showerror("Invalid Input","All required fields must be filled in. Please complete the form.")
            return
        
        if len(national_id.get()) != 10:
            messagebox.showerror("Invalid Input","The national ID must contain exactly 10 digits.")
            return

        if first_name.get()[0].isupper() != True or last_name.get()[0].isupper() != True:
            messagebox.showerror("Invalid Input","The first letter of both the first and last names must be uppercase.")
            return

        # Get the current date
        time = datetime.now()
        time = f"{time.year}/{time.month}/{time.day}"

        # Save the user information to the database
        cursor.execute("INSERT INTO users(national_id,first_name,last_name,email,mobile_number,address,gender,membership_date) VALUES(?,?,?,?,?,?,?,?)",(national_id.get(),first_name.get(),last_name.get(),email.get(),mobile_number.get(),address.get(),gender.get(),time))
        connection.commit()

        # Display a success message
        messagebox.showinfo("Success","The user has been successfully registered.")

        # Clear the input fields
        for x in entrys:
            x.delete(0,END)


    # Add New User button
    Button(form_frame,text="Add New User",font=("Arial",15),command=save_to_db).pack(pady=50)

labels = []

# Search for a user
def search_users():

    # Clear the content frame
    for widget in content_frame.winfo_children():
        widget.destroy()

    Label(content_frame,text="Search Users",font=("Arial",30)).pack()
    Label(content_frame,text="Search among users by National ID:",font=("Arial",20)).pack(pady=50)

    # Get the user's National ID
    s_national_id_frame = Frame(content_frame)
    s_national_id_frame.pack(pady=10)

    Label(s_national_id_frame,text="National ID:",font=("Arial",18)).pack(side="left")
    s_national_id = Entry(s_national_id_frame,font=("Arial",15))
    s_national_id.pack(side="left",padx=50)

    # Search for the user
    def search():

        # Clear previous search results
        for x in labels:
            x.config(text="")

        # Validate the entered information
        if len(s_national_id.get()) != 10:
            messagebox.showerror("Invalid Input","The national ID must contain exactly 10 digits.")
            return

        # Search for the user
        cursor.execute("SELECT * FROM users WHERE national_id = ? ",(s_national_id.get(),))
        result = cursor.fetchone()

        if result == None:
            messagebox.showerror("Not found","No user was found with the provided national ID.")
            s_national_id.delete(0,END)
            return
        else:
            # Display the search results
            show_result_frame = Frame(content_frame)
            show_result_frame.pack(pady=10)
            L1 =Label(show_result_frame,text="User Information:",font=("Arial",20))
            L1.pack()
            L2 = Label(content_frame,text=f"User ID: {result[0]}",font=("Arial",18))
            L2.pack(pady=40)
            L3 = Label(content_frame,text=f"Full Name: {result[2]} {result[3]}",font=("Arial",18))
            L3.pack(pady=20)
            L4 = Label(content_frame,text=f"National ID: {result[1]}",font=("Arial",18))
            L4.pack(pady=20)
            L5 = Label(content_frame,text=f"Email Address: {result[4]}",font=("Arial",18))
            L5.pack(pady=20)
            L6 = Label(content_frame,text=f"Mobile Number: {result[5]}",font=("Arial",18))
            L6.pack(pady=20)
            L7 = Label(content_frame,text=f"Address: {result[6]}",font=("Arial",18))
            L7.pack(pady=20)
            L9 = Label(content_frame,text=f"Membership Date : {result[9]}",font=("Arial",18))
            L9.pack(pady=20)
            if result[7] == 1:
                L8 = Label(content_frame,text="Gender: Male",font=("Arial",18))
                L8.pack(pady=25)
            else:
                L8 = Label(content_frame,text="Gender: Female",font=("Arial",18))
                L8.pack(pady=25)

        labels.append(L1)
        labels.append(L2)
        labels.append(L3)
        labels.append(L4)
        labels.append(L5)
        labels.append(L6)
        labels.append(L7)
        labels.append(L8)
        labels.append(L9)

    # Search button
    Button(s_national_id_frame,text="Search",font=("Arial",15),command=search).pack()

# Create the books table in the database
cursor.execute("CREATE TABLE IF NOT EXISTS books(serial_number INTEGER PRIMARY KEY AUTOINCREMENT,name TEXT,subject TEXT,year_of_publication INTEGER,author TEXT,national_id_holder TEXT,shelf_address TEXT,delivery_time TEXT,time_reversal TEXT)")
connection.commit()


# Add a new book
def add_n_book():

    # Initialize input fields
    entrys = []

    # Clear the content frame
    for widget in content_frame.winfo_children():
        widget.destroy()

    # Create section headings and labels
    Label(content_frame,text="Add New Book",font=("Arial",30)).pack()
    Label(content_frame,text="Please fill out the form below to add a new book:",font=("Arial",20)).pack(pady=50)

    # Get the book information
    # Book title field
    name_frame = Frame(content_frame)
    name_frame.pack(pady=10)
    Label(name_frame,text="Book Title:",font=("Arial",18),anchor="w",width=18).pack(side="left")
    name = Entry(name_frame,font=("Arial",15))
    name.pack(side="left",padx=10)
    entrys.append(name)

    # Subject field
    subject_frame = Frame(content_frame)
    subject_frame.pack(pady=10)
    Label(subject_frame, text="Subject:", font=("Arial", 18), width=18, anchor="w").pack(side="left")
    subject = Entry(subject_frame, font=("Arial", 15))
    subject.pack(side="left", padx=10)
    entrys.append(subject)

    # Author field
    author_frame = Frame(content_frame)
    author_frame.pack(pady=10)
    Label(author_frame,text="Author:",font=("Arial",18),anchor="w",width=18).pack(side="left")
    author = Entry(author_frame,font=("Arial",15))
    author.pack(side="left",padx=10)
    entrys.append(author)

    # Publication year field
    publication_frame = Frame(content_frame)
    publication_frame.pack(pady=10)
    Label(publication_frame, text="Publication Year:", font=("Arial", 18), width=18, anchor="w").pack(side="left")
    publication = Entry(publication_frame, font=("Arial", 15))
    publication.pack(side="left", padx=10)
    entrys.append(publication)

    # Shelf location field
    shelf_address_frame = Frame(content_frame)
    shelf_address_frame.pack(pady=10)
    Label(shelf_address_frame,text="Shelf Address:",font=("Arial",18),anchor="w",width=18).pack(side="left")
    shelf_address = Entry(shelf_address_frame,font=("Arial",15))
    shelf_address.pack(side="left",padx=10)
    entrys.append(shelf_address)
    
    # Save the book information to the database
    def add_db():

        if name.get() == "" or subject.get() == "" or author.get() == "" or publication.get() == "" or shelf_address.get() == "":
            messagebox.showerror("Invalid Input","All required fields must be filled in. Please complete the form.")
            return

        if publication.get().isdigit() != True:
            messagebox.showerror("Invalid Input","The publication year must contain only digits.")
            return

        cursor.execute("INSERT INTO books(name,subject,author,year_of_publication,shelf_address) VALUES(?,?,?,?,?)",(name.get(),subject.get(),author.get(),int(publication.get()),shelf_address.get()))
        connection.commit()

        messagebox.showinfo("Success","The information has been successfully saved.")

        # Clear the input fields
        for x in entrys:
            x.delete(0,END)
        
    # Add Book button
    Button(content_frame,text="Add Book",command=add_db,font=("Arial",15)).pack(pady=50)


# Manage book loans and returns
def book_management():

    # Initialize input fields
    entrys = []

    # Clear the content frame
    for widget in content_frame.winfo_children():
        widget.destroy()

    # Create section headings and labels
    Label(content_frame,text="Book Management",font=("Arial",30)).pack()

    # Book lending section
    Label(content_frame,text="Please fill out the form below to lend a book:",font=("Arial",20)).pack(pady=50)

    # Get the book and borrower information
    # Book information
    book_serial_number_frame = Frame(content_frame)
    book_serial_number_frame.pack(pady=10)
    Label(book_serial_number_frame,text="Book ID:",font=("Arial",18),anchor="w",width=18).pack(side="left")
    book_serial_number = Entry(book_serial_number_frame,font=("Arial",15))
    book_serial_number.pack(side="left",padx=10)
    entrys.append(book_serial_number)

    # Borrower information
    horder_nid_frame = Frame(content_frame)
    horder_nid_frame.pack(pady=30)
    Label(horder_nid_frame,text="Recipient's National ID:",font=("Arial",18),anchor="w",width=18).pack(side="left")
    horder_nid = Entry(horder_nid_frame,font=("Arial",15))
    horder_nid.pack(side="left",padx=10)
    entrys.append(horder_nid)

    # Book lending section
    def lending():

        # Check that all required fields are filled in
        if book_serial_number.get() == "" or horder_nid.get() == "":
            messagebox.showerror("Invalid Input","All required fields must be filled in. Please complete the form.")
            return

        # Check whether the borrower exists in the database
        cursor.execute("SELECT * FROM users WHERE national_id = ?",(horder_nid.get(),))
        result = cursor.fetchone()
        if result == None:
            messagebox.showerror("Error","No user was found with the provided national ID.")
            return

        # Validate numeric input
        if book_serial_number.get().isdigit() != True or horder_nid.get().isdigit() != True:
            messagebox.showerror("Invalid Input","The book ID and national ID must contain only digits.")
            return

        # Check whether the book exists in the database
        cursor.execute("SELECT * FROM books WHERE serial_number = ?",(int(book_serial_number.get()),))
        result2 = cursor.fetchone()
        if result2 == None:
            messagebox.showerror("Error","No book was found with the provided book ID.")
            return

        # Save the loan information to the database
        
        # Check whether the user already has an active loan
        if result[8] != None:
            messagebox.showerror("Error","This user already has an active book loan.")
            return

        # Check whether the book is already borrowed
        cursor.execute("SELECT * FROM users WHERE book = ?",(int(book_serial_number.get()),))
        result3 = cursor.fetchone()
        if result3 != None:
            messagebox.showinfo("Error","This book is already borrowed.")
            return

        # Get the current date
        time = datetime.now()
        time_reversal = time + timedelta(days=14)

        time = f"{time.year}/{time.month}/{time.day}" 
        time_reversal = f"{time_reversal.year}/{time_reversal.month}/{time_reversal.day}"

        # Update the users table
        cursor.execute("UPDATE users SET book = ? WHERE national_id = ?",(int(book_serial_number.get()),horder_nid.get()))
        connection.commit()

        # Update the books table
        cursor.execute("UPDATE books SET national_id_holder = ? , delivery_time = ? , time_reversal = ? WHERE serial_number = ?",(horder_nid.get(),time,time_reversal,int(book_serial_number.get())))
        connection.commit()


        messagebox.showinfo("Success","The information has been successfully saved.")

        # Clear the input fields
        for x in entrys:
            x.delete(0,END)

    # Lend Book button
    Button(content_frame,text="Submit",font=("Arial",15),command=lending).pack(pady=50)


    # Book return section
    # Create section headings and labels
    Label(content_frame,text="Please fill out the form below to return a book:",font=("Arial",20)).pack(pady=50)

    # Get the book and borrower information
    # Book information
    book_serial_number_frame2 = Frame(content_frame)
    book_serial_number_frame2.pack(pady=10)
    Label(book_serial_number_frame2,text="Book ID:",font=("Arial",18),anchor="w",width=18).pack(side="left")
    book_serial_number2 = Entry(book_serial_number_frame2,font=("Arial",15))
    book_serial_number2.pack(side="left",padx=10)
    entrys.append(book_serial_number2)

    # Borrower information
    horder_nid_frame2 = Frame(content_frame)
    horder_nid_frame2.pack(pady=30)
    Label(horder_nid_frame2,text="Recipient's National ID:",font=("Arial",18),anchor="w",width=18).pack(side="left")
    horder_nid2 = Entry(horder_nid_frame2,font=("Arial",15))
    horder_nid2.pack(side="left",padx=10)
    entrys.append(horder_nid2)

    # Process the book return
    def receive_book():

        # Check that all required fields are filled in
        if book_serial_number2.get() == "" or horder_nid2.get() == "":
            messagebox.showerror("Invalid Input","All required fields must be filled in. Please complete the form.")
            return

        # Validate numeric input
        if book_serial_number2.get().isdigit() != True or horder_nid2.get().isdigit() != True:
            messagebox.showerror("Invalid Input","The book ID and national ID must contain only digits.")
            return

        # Check whether the borrower and book exist in the database
        cursor.execute("SELECT * FROM users WHERE national_id = ?",(horder_nid2.get(),))
        result = cursor.fetchone()
        cursor.execute("SELECT * FROM books WHERE serial_number = ?",(int(book_serial_number2.get()),))
        result2 = cursor.fetchone()
        if result == None or result2 == None:
            messagebox.showerror("Error","The provided book ID or national ID does not exist in the database.")
            return

        # Verify that the book matches the borrower's active loan
        if result2[5] != horder_nid2.get() or result[8] != int(book_serial_number2.get()):
            messagebox.showerror("Error","The specified book is not currently borrowed by this user.")
            return

        # Update the books table
        cursor.execute("UPDATE books SET national_id_holder = ? , delivery_time = ? , time_reversal = ? WHERE serial_number = ?",(None,None,None,int(book_serial_number2.get())))
        connection.commit()

        # Clear the user's borrowed book information
        cursor.execute("UPDATE users SET book = ? WHERE national_id = ?",(None,horder_nid2.get()))
        connection.commit()

        messagebox.showinfo("Success","The information has been successfully saved.")

        # Clear the input fields
        for x in entrys:
            x.delete(0,END)

    # Return Book button
    Button(content_frame,text="Submit",font=("Arial",15),command=receive_book).pack(pady=50)

# Display the list of borrowed books
def borrowed_books_list():

    # Clear the content frame
    for widget in content_frame.winfo_children():
        widget.destroy()

    # Create section headings and labels
    Label(content_frame,text="Borrowed Books",font=("Arial",30)).pack()

    # Display borrowed book information
    Label(content_frame,text="Serial Number        Book Name        Borrower Name        Borrower Mobile Number        Due Date",font=("Arial",20)).pack(pady=50)
    canvas = Canvas(content_frame, width=1500, height=10, highlightthickness=0)
    canvas.pack()
    canvas.create_line(0, 5, 1500, 5, fill="black", width=3)

    # Retrieve book records from the database
    cursor.execute("SELECT * FROM books")
    result = cursor.fetchall()

    # Retrieve borrower details for each borrowed book
    if result != None:
        for book in result:
            if book[5] != None:
                cursor.execute("SELECT first_name,last_name,mobile_number FROM users WHERE national_id = ?",(book[5],))
                result1 = cursor.fetchone()
                Label(content_frame,text=f"{book[0]}            {book[1]}            {result1[0]} {result1[1]}            {result1[2]}              {book[8]}",font=("Arial",18)).pack(pady=20)

    

# Add New User button
Button(main_frame,text="Add New User",width=15,font=("Arial",15),command=add_user).pack(pady=40)

# Search User button
Button(main_frame,text="Search User",width=15,font=("Arial",15),command=search_users).pack(pady=40)

# Add New Book button
Button(main_frame,text="Add New Book",width=15,font=("Arial",15),command=add_n_book).pack(pady=40)

# Book Management button
Button(main_frame,text="Book Management",font=("Arial",15),width=15,command=book_management).pack(pady=40)

# Borrowed Books button
Button(main_frame,text="Borrowed Books",font=("Arial",15),width=15,command=borrowed_books_list).pack(pady=40)

# Display the library name
Label(main_frame,text=library_name,font=("Arial",15),width=18,bg="blue").pack(side="bottom")


# Display the current time and date
def update_time():
    time_s = datetime.now()

    date_text = time_s.strftime("%Y/%m/%d")
    time_text = time_s.strftime("%H:%M:%S")

    time.config(text=f"Time : {time_text}")
    date.config(text=f"Date : {date_text}")

    app.after(1000,update_time)

dt_frame = Frame(main_frame,bg="blue")
dt_frame.pack(side="bottom",pady=20)
time = Label(dt_frame,font=("Arial",18),bg="blue")
date = Label(dt_frame,font=("Arial",18),bg="blue")
time.pack(side="bottom",pady=20)
date.pack(side="bottom")

update_time()

if __name__ == "__main__":
    app.mainloop()