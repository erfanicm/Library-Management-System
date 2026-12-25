
import tkinter as tk
from datetime import datetime

def update_clock():
    now = datetime.now()

    date_text = now.strftime("%Y/%m/%d")
    time_text = now.strftime("%H:%M:%S")

    date_label.config(text=f"Date: {date_text}")
    time_label.config(text=f"Time: {time_text}")

    root.after(1000, update_clock)


root = tk.Tk()
root.title("System Date & Time")
root.geometry("400x200")
root.configure(bg="#1e1e2e")

date_label = tk.Label(
    root,
    font=("Arial", 20),
    fg="white",
    bg="#1e1e2e"
)
date_label.pack(pady=20)

time_label = tk.Label(
    root,
    font=("Arial", 30, "bold"),
    fg="#00ff99",
    bg="#1e1e2e"
)
time_label.pack()

update_clock()

root.mainloop()
