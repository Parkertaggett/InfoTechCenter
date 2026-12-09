import tkinter as tk
# Create main window
window = tk.Tk()
window.title("InfoTechCenter")
window.geometry("600x500")
window.configure(bg="#101820")
window.resizable(False, False)

# Loading screen
loading_title = tk.Label(
    window,
    text="INFOTECHCENTER",
    font=("Arial", 26, "bold"),
    fg="#00BFFF",
    bg="#101820"
)
loading_title.pack(pady=(140, 15))

loading_subtitle = tk.Label(
    window,
    text="INITIALIZING SYSTEM...",
    font=("Arial", 11),
    fg="#AAB7C4",
    bg="#101820"
)
loading_subtitle.pack(pady=10)

# Progress bar background
bar_background = tk.Frame(
    window,
    bg="#303B46",
    width=350,
    height=12
)
bar_background.pack(pady=15)
bar_background.pack_propagate(False)

# Progress bar
progress_bar = tk.Frame(
    bar_background,
    bg="#00BFFF",
    width=0,
    height=12
)
progress_bar.place(x=0, y=0)

progress_text = tk.Label(
    window,
    text="0%",
    font=("Arial", 10),
    fg="white",
    bg="#101820"
)
progress_text.pack(pady=5)


# Loading animation
def load_system(progress=0):
    if progress <= 100:
        progress_bar.config(width=int(350 * progress / 100))
        progress_text.config(text=f"{progress}%")
        window.after(40, load_system, progress + 2)
    else:
        show_welcome_screen()


# Welcome screen
def show_welcome_screen():

    # Clear loading screen
    for widget in window.winfo_children():
        widget.destroy()

    # Welcome message
    welcome = tk.Label(
        window,
        text="WELCOME ABOARD!",
        font=("Arial", 28, "bold"),
        fg="white",
        bg="#101820"
    )
    welcome.pack(pady=(65, 20))

    # Passenger greeting
    greeting = tk.Label(
        window,
        text="Hello, Passenger!",
        font=("Arial", 20, "bold"),
        fg="#00BFFF",
        bg="#101820"
    )
    greeting.pack(pady=15)

    # Information message
    message = tk.Label(
        window,
        text="Thank you for choosing to ride with us.\n\n"
             "Your comfort and safety are our priority.\n"
             "Please fasten your seatbelt before departure.\n\n"
             "Sit back, relax, and enjoy the journey!",
        font=("Arial", 13),
        fg="#D5DDE5",
        bg="#101820",
        justify="center"
    )
    message.pack(pady=20)

    # Safety reminder
    safety = tk.Label(
        window,
        text="SAFETY FIRST  |  COMFORT ALWAYS",
        font=("Arial", 12, "bold"),
        fg="#00FF99",
        bg="#101820"
    )
    safety.pack(pady=20)

    # Bottom message
    footer = tk.Label(
        window,
        text="HAVE A SAFE AND ENJOYABLE RIDE!",
        font=("Arial", 15, "bold"),
        fg="white",
        bg="#101820"
    )
    footer.pack(pady=20)


# Start loading
load_system()

# Keep window open
window.mainloop()
# Gas information
gas_level = 75
mpg = 28
tank_capacity = 15

# Calculate miles until empty
miles_until_empty = (gas_level / 100) * mpg * tank_capacity

# Create new window
window = tk.Tk()
window.title("Car InfoTechCenter - Gas Information")
window.geometry("450x400")
window.configure(bg="#1c1c1c")

# Title
title = tk.Label(
    window,
    text="CAR INFO TECH CENTER",
    font=("Arial", 18, "bold"),
    fg="white",
    bg="#1c1c1c"
)
title.pack(pady=20)

# Fuel heading
heading = tk.Label(
    window,
    text="FUEL INFORMATION",
    font=("Arial", 14, "bold"),
    fg="#00ff99",
    bg="#1c1c1c"
)
heading.pack(pady=10)

# Gas level
gas_label = tk.Label(
    window,
    text=f"Gas Level: {gas_level}%",
    font=("Arial", 14),
    fg="white",
    bg="#1c1c1c"
)
gas_label.pack(pady=8)

# MPG
mpg_label = tk.Label(
    window,
    text=f"Fuel Efficiency: {mpg} MPG",
    font=("Arial", 14),
    fg="white",
    bg="#1c1c1c"
)
mpg_label.pack(pady=8)

# Miles until empty
miles_label = tk.Label(
    window,
    text=f"Miles Until Empty: {miles_until_empty:.0f} miles",
    font=("Arial", 14),
    fg="white",
    bg="#1c1c1c"
)
miles_label.pack(pady=8)

# Low gas warning
if gas_level <= 20:
    warning = "WARNING: LOW GAS!"
    color = "red"
else:
    warning = "Gas Level: Good"
    color = "#00ff99"

warning_label = tk.Label(
    window,
    text=warning,
    font=("Arial", 14, "bold"),
    fg=color,
    bg="#1c1c1c"
)
warning_label.pack(pady=20)

# Keep window open
window.mainloop()
