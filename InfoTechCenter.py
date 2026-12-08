import tkinter as tk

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