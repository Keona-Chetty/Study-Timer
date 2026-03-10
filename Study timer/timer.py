import tkinter as tk
import winsound  # for beep sound on Windows

# ---------- GLOBAL VARIABLES ----------
time_left = 0
running = False
mode = "Study"

# ---------- TIMER FUNCTIONS ----------
def play_sound():
    """Play a short beep when time is up."""
    winsound.Beep(1000, 500)
    winsound.Beep(1000, 500)
    winsound.Beep(1000, 500)

def update_timer():
    global time_left, mode
    if running and time_left > 0:
        minutes = time_left // 60
        seconds = time_left % 60
        timer_label.config(text=f"{minutes:02}:{seconds:02}")
        time_left -= 1
        root.after(1000, update_timer)
    elif time_left == 0:
        play_sound()
        if mode == "Study":
            start_break()
        else:
            start_study()

def start_timer():
    global running, time_left
    if not running:
        # Get study time from user input
        study_minutes = int(study_entry.get())
        time_left = study_minutes * 60
        running = True
        update_timer()

def reset_timer():
    global running, time_left, mode
    running = False
    mode = "Study"
    time_left = int(study_entry.get()) * 60
    timer_label.config(text=f"{study_entry.get()}:00")
    mode_label.config(text="Study Time")

def start_study():
    global time_left, mode, running
    mode = "Study"
    time_left = int(study_entry.get()) * 60
    mode_label.config(text="Study Time")
    running = True
    update_timer()

def start_break():
    global time_left, mode, running
    mode = "Break"
    time_left = int(break_entry.get()) * 60
    mode_label.config(text="Break Time")
    running = True
    update_timer()


# ---------- GUI SETUP ----------
root = tk.Tk()
root.title("Study Timer")
root.geometry("450x300")
root.configure(bg="#0f172a")  # dark background

# Mode Label
mode_label = tk.Label(
    root,
    text="Study Time",
    font=("Arial", 18),
    fg="#38bdf8",  # blue neon
    bg="#0f172a"
)
mode_label.pack(pady=10)

# Timer Display
timer_label = tk.Label(
    root,
    text="00:00",
    font=("Courier", 60, "bold"),
    fg="#22c55e",  # green neon
    bg="#0f172a"
)
timer_label.pack(pady=10)

# User input for times
input_frame = tk.Frame(root, bg="#0f172a")
input_frame.pack(pady=10)

tk.Label(input_frame, text="Study Minutes:", fg="white", bg="#0f172a").grid(row=0, column=0, padx=5)
study_entry = tk.Entry(input_frame, width=5)
study_entry.insert(0, "25")  # default 25 minutes
study_entry.grid(row=0, column=1, padx=5)

tk.Label(input_frame, text="Break Minutes:", fg="white", bg="#0f172a").grid(row=0, column=2, padx=5)
break_entry = tk.Entry(input_frame, width=5)
break_entry.insert(0, "5")  # default 5 minutes
break_entry.grid(row=0, column=3, padx=5)

# Buttons
button_frame = tk.Frame(root, bg="#0f172a")
button_frame.pack(pady=10)

start_btn = tk.Button(button_frame, text="Start", command=start_timer, bg="#22c55e", fg="white", width=10)
start_btn.grid(row=0, column=0, padx=10)

reset_btn = tk.Button(button_frame, text="Reset", command=reset_timer, bg="#ef4444", fg="white", width=10)
reset_btn.grid(row=0, column=1, padx=10)

root.mainloop()