from tkinter import *
import sqlite3

#app window configs
app = Tk()
app.state("zoomed")
app.resizable(width=False,height=False)

#connecting to the database
connection = sqlite3.connect('database.db')
cursor = connection.cursor()


if __name__ == "__main__":
    app.mainloop()