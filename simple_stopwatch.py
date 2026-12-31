
import tkinter as tk
from time import perf_counter

# Variables
running = False
start_time = 0
elapsed_time = 0
lap_number = 0


# Convert seconds into HH:MM:SS.CS
def format_time(seconds):
    hours = int(seconds // 3600)
    minutes = int((seconds % 3600) // 60)
    secs = int(seconds % 60)
    centiseconds = int((seconds * 100) % 100)

    return f"{hours:02}:{minutes:02}:{secs:02}.{centiseconds:02}"


# Update stopwatch display
def update_timer():
    if running:
        current_time = elapsed_time + (perf_counter() - start_time)

        timer_label.config(text=format_time(current_time))

        root.after(10, update_timer)


# Start stopwatch
def start():
    global running, start_time

    if not running:
        running = True
        start_time = perf_counter()

        status_label.config(text="● RUNNING", fg="#22c55e")

        start_button.config(state="disabled")
        stop_button.config(state="normal")
        lap_button.config(state="normal")

        update_timer()


# Stop stopwatch
def stop():
    global running, elapsed_time

    if running:
        elapsed_time += perf_counter() - start_time
        running = False

        status_label.config(text="● PAUSED", fg="#f59e0b")

        start_button.config(state="normal")
        stop_button.config(state="disabled")


# Reset stopwatch
def reset():
    global running, elapsed_time, lap_number

    running = False
    elapsed_time = 0
    lap_number = 0

    timer_label.config(text="00:00:00.00")
    status_label.config(text="● READY", fg="#60a5fa")

    start_button.config(state="normal")
    stop_button.config(state="disabled")
    lap_button.config(state="disabled")

    lap_list.delete(0, tk.END)


# Record lap time
def lap():
    global lap_number

    if running:
        lap_number += 1

        current_time = elapsed_time + (perf_counter() - start_time)

        lap_text = f"Lap {lap_number}     {format_time(current_time)}"

        lap_list.insert(tk.END, lap_text)


# Main window
root = tk.Tk()
root.title("Smart Stopwatch")
root.geometry("550x600")
root.resizable(False, False)
root.configure(bg="#111827")


# Heading
heading = tk.Label(
    root,
    text="⏱ SMART STOPWATCH",
    font=("Arial", 22, "bold"),
    bg="#A3ECBE",
    fg="#4baed8"
)
heading.pack(pady=25)


# Timer display box
timer_frame = tk.Frame(
    root,
    bg="#1f2937",
    padx=20,
    pady=30
)
timer_frame.pack(padx=30, fill="x")


timer_label = tk.Label(
    timer_frame,
    text="00:00:00.00",
    font=("Consolas", 34, "bold"),
    bg="#1f2937",
    fg="white"
)
timer_label.pack()


# Status
status_label = tk.Label(
    root,
    text="● READY",
    font=("Arial", 12, "bold"),
    bg="#111827",
    fg="#60a5fa"
)
status_label.pack(pady=15)


# Buttons section
button_frame = tk.Frame(root, bg="#111827")
button_frame.pack(pady=15)


start_button = tk.Button(
    button_frame,
    text="▶ START",
    command=start,
    width=10,
    font=("Arial", 11, "bold"),
    bg="#16a34a",
    fg="white",
    relief="flat",
    cursor="hand2"
)
start_button.pack(side="left", padx=5)


stop_button = tk.Button(
    button_frame,
    text="■ STOP",
    command=stop,
    width=10,
    font=("Arial", 11, "bold"),
    bg="#B00D0D",
    fg="white",
    relief="flat",
    state="disabled",
    cursor="hand2"
)
stop_button.pack(side="left", padx=5)


lap_button = tk.Button(
    button_frame,
    text="🏁 LAP",
    command=lap,
    width=10,
    font=("Arial", 11, "bold"),
    bg="#c7e036",
    fg="white",
    relief="flat",
    state="disabled",
    cursor="hand2"
)
lap_button.pack(side="left", padx=5)


reset_button = tk.Button(
    root,
    text="↻ RESET",
    command=reset,
    width=15,
    font=("Arial", 11, "bold"),
    bg="#b67a45",
    fg="white",
    relief="flat",
    cursor="hand2"
)
reset_button.pack(pady=10)


# Lap history heading
lap_heading = tk.Label(
    root,
    text="LAP HISTORY",
    font=("Arial", 12, "bold"),
    bg="#000000",
    fg="#38bdf8"
)
lap_heading.pack(pady=10)


# Lap history list
lap_list = tk.Listbox(
    root,
    width=45,
    height=8,
    font=("Consolas", 11),
    bg="#1f2937",
    fg="white",
    selectbackground="#2563eb",
    relief="flat",
    borderwidth=0
)
lap_list.pack(padx=30, fill="x")


# Footer
footer = tk.Label(
    root,
    text="Made with Python & Tkinter",
    font=("Arial", 9),
    bg="#111827",
    fg="#9ca3af"
)
footer.pack(pady=15)


# Run application
root.mainloop()
