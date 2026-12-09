
import tkinter as tk

# Gas information
gas_level = 75
mpg = 28
tank_capacity = 15

# Calculate miles until empty
miles_until_empty = (gas_level / 100) * mpg * tank_capacity

# Create main window
window = tk.Tk()
window.title("InfoTechCenter")
window.geometry("600x500")
window.configure(bg="#101820")
window.resizable(False, False)


# Clear current screen
def clear_screen():
    for widget in window.winfo_children():
        widget.destroy()


# FUEL SCREEN
def show_fuel_screen():

    clear_screen()

    # Title
    title = tk.Label(
        window,
        text="CAR INFOTECHCENTER",
        font=("Arial", 22, "bold"),
        fg="white",
        bg="#101820"
    )
    title.pack(pady=30)

    # Fuel heading
    heading = tk.Label(
        window,
        text="FUEL INFORMATION",
        font=("Arial", 16, "bold"),
        fg="#00FF99",
        bg="#101820"
    )
    heading.pack(pady=10)

    # Gas level
    gas_label = tk.Label(
        window,
        text=f"Gas Level: {gas_level}%",
        font=("Arial", 15),
        fg="white",
        bg="#101820"
    )
    gas_label.pack(pady=10)

    # MPG
    mpg_label = tk.Label(
        window,
        text=f"Fuel Efficiency: {mpg} MPG",
        font=("Arial", 15),
        fg="white",
        bg="#101820"
    )
    mpg_label.pack(pady=10)

    # Miles until empty
    miles_label = tk.Label(
        window,
        text=f"Miles Until Empty: {miles_until_empty:.0f} miles",
        font=("Arial", 15),
        fg="white",
        bg="#101820"
    )
    miles_label.pack(pady=10)

    # Low gas warning
    if gas_level <= 20:
        warning = "WARNING: LOW GAS!"
        color = "red"
    else:
        warning = "Gas Level: Good"
        color = "#00FF99"

    warning_label = tk.Label(
        window,
        text=warning,
        font=("Arial", 15, "bold"),
        fg=color,
        bg="#101820"
    )
    warning_label.pack(pady=20)


# WELCOME SCREEN
def show_welcome_screen():

    clear_screen()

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
    message.pack(pady=15)

    # Safety reminder
    safety = tk.Label(
        window,
        text="SAFETY FIRST | COMFORT ALWAYS",
        font=("Arial", 12, "bold"),
        fg="#00FF99",
        bg="#101820"
    )
    safety.pack(pady=10)

    # FUEL BUTTON
    fuel_button = tk.Button(
        window,
        text="FUEL",
        font=("Arial", 15, "bold"),
        fg="white",
        bg="#0077CC",
        activebackground="#00BFFF",
        activeforeground="white",
        width=15,
        height=2,
        relief="flat",
        command=show_fuel_screen
    )
    fuel_button.pack(pady=15)


# LOADING SCREEN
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
        progress_bar.config(
            width=int(350 * progress / 100)
        )
        progress_text.config(text=f"{progress}%")

        window.after(40, load_system, progress + 2)

    else:
        show_welcome_screen()


# Start loading
load_system()

# Keep window open
window.mainloop()
