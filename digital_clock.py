# Program to make a digital clock

import tkinter as tk
from time import strftime


# Function to update the time every second
def update_time():
    current_time = strftime("%I:%M:%S %p")
    clock_label.config(text=current_time)
    clock_label.after(1000, update_time)


# Create the main window
root = tk.Tk()

# Window settings
root.title("Digital Clock")
root.geometry("920x220")
root.resizable(False, False)

# Create the clock label
clock_label = tk.Label(
    root,
    font=("Arial", 100),
    background="black",
    foreground="cyan"
)

clock_label.pack(padx=10, pady=10)

# Start updating the clock
update_time()

# Run the application
root.mainloop()