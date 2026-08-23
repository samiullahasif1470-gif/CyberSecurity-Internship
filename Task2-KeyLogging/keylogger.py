import tkinter as tk
from datetime import datetime

LOG_FILE = "keystrokes.txt"


def log_key(event):
    key = event.keysym

    # Special keys ko readable names dein
    if key == "space":
        key = "[SPACE]"
    elif key == "Return":
        key = "[ENTER]"
    elif key == "BackSpace":
        key = "[BACKSPACE]"
    elif key == "Tab":
        key = "[TAB]"

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with open(LOG_FILE, "a", encoding="utf-8") as file:
        file.write(f"{timestamp} - {key}\n")

    status_label.config(text=f"Captured: {key}")


def clear_log():
    with open(LOG_FILE, "w", encoding="utf-8") as file:
        file.write("")

    status_label.config(text="Log cleared")


root = tk.Tk()
root.title("Safe Key Logging Simulator")
root.geometry("600x350")

title = tk.Label(
    root,
    text="Key Logging Simulator",
    font=("Arial", 20, "bold")
)
title.pack(pady=20)

info = tk.Label(
    root,
    text="Type inside this window to simulate keystroke logging.\n"
         "Only keys typed while this window is active are recorded.",
    font=("Arial", 11)
)
info.pack(pady=10)

text_box = tk.Text(
    root,
    height=7,
    width=55,
    font=("Arial", 12)
)
text_box.pack(pady=10)

status_label = tk.Label(
    root,
    text="Waiting for keystrokes...",
    font=("Arial", 10)
)
status_label.pack(pady=5)

clear_button = tk.Button(
    root,
    text="Clear Log",
    command=clear_log
)
clear_button.pack(pady=5)

text_box.bind("<Key>", log_key)

text_box.focus_set()

root.mainloop()