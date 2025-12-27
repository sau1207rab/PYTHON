import tkinter as tk
from datetime import datetime

# Function to determine greeting based on current time
def get_greeting():
    current_hour = datetime.now().hour
    if 5 <= current_hour < 12:
        return "Good Morning!"
    elif 12 <= current_hour < 17:
        return "Good Afternoon!"
    elif 17 <= current_hour < 21:
        return "Good Evening!"
    else:
        return "Good Night!"

# Create the main window
root = tk.Tk()
root.title("Time-Based Greeting")
root.geometry("300x100")

# Create a label with the greeting
greeting = get_greeting()
label = tk.Label(root, text=greeting, font=("Arial", 16))
label.pack(pady=20)

# Run the GUI event loop
root.mainloop()
