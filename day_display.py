import tkinter as tk
import time

def update_day():
    current_day = time.strftime('%A')
    day_label.config(text=current_day)
    root.after(1000, update_day)

root = tk.Tk()
root.title("Today Is...")

label = tk.Label(root, text="Today is:", font=("Helvetica", 20))
label.pack()

day_label = tk.Label(root, font=("Helvetica", 40))
day_label.pack()

update_day()
root.mainloop()
