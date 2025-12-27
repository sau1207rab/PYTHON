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

# Student data
students = [
    (10, "SK", 65, "PYTHON"),
    (11, "VC", 68, "Cloud"),
    (12, "AK", 75, "PYTHON"),
    (13, "SD", 70, "C++")
]

# Create the main window
root = tk.Tk()
root.title("Student Information")
root.geometry("400x250")

# Greeting label
greeting = get_greeting()
greeting_label = tk.Label(root, text=greeting, font=("Arial", 16))
greeting_label.pack(pady=10)

# Header label
header = tk.Label(root, text="SNo\tName\tMarks\tSubject", font=("Arial", 12, "bold"))
header.pack()

# Display student data
for sno, sname, marks, sub in students:
    student_info = f"{sno}\t{sname}\t{marks}\t{sub}"
    label = tk.Label(root, text=student_info, font=("Arial", 12))
    label.pack()

# Run the GUI event loop
root.mainloop()
