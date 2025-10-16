import tkinter as tk
from tkinter import messagebox

# ---------- logic ----------
def to_celsius(x):
    return (x - 32) * 5 / 9

def to_fahrenheit(c):
    return (c * 9 / 5) + 32

def convert():
    try:
        value = float(entry_value.get().strip())
        if var_mode.get() == "FtoC":
            result = round(to_celsius(value))
            label_result.config(text=f"{value:.0f}°F = {result}°C")
        else:
            result = round(to_fahrenheit(value))
            label_result.config(text=f"{value:.0f}°C = {result}°F")
    except ValueError:
        messagebox.showerror("Error", "Por favor ingresa un número válido.")

# ---------- UI ----------
root = tk.Tk()
root.title("Temperature Converter")
root.geometry("520x380")
BG = "black"
root.configure(bg=BG)

# Fonts
title_font  = ("Helvetica", 40, "bold")
label_font  = ("Helvetica", 20)
entry_font  = ("Helvetica", 20)
radio_font  = ("Helvetica", 20)
result_font = ("Helvetica", 25, "bold")

# Container frame to center everything
main = tk.Frame(root, bg=BG)
main.pack(expand=True)

# Title
tk.Label(main, text="Temperature Converter",
         fg="aqua", bg=BG, font=title_font).pack(pady=(10, 18))

# Input
tk.Label(main, text="Desired Temperature:", fg="white", bg=BG, font=label_font).pack()
entry_value = tk.Entry(main, width=10, justify="center",
                       font=entry_font, bg="#2a2a2a", fg="white",
                       relief="flat", insertbackground="white")
entry_value.pack(pady=10)

# Mode (radio buttons)
var_mode = tk.StringVar(value="FtoC")
mode_frame = tk.Frame(main, bg=BG)
mode_frame.pack(pady=6)

tk.Radiobutton(mode_frame, text="Fahrenheit → Celsius",
               variable=var_mode, value="FtoC",
               bg=BG, fg="white", selectcolor="#2a2a2a",
               activebackground=BG, font=radio_font).pack(anchor="w", padx=40)
tk.Radiobutton(mode_frame, text="Celsius → Fahrenheit",
               variable=var_mode, value="CtoF",
               bg=BG, fg="white", selectcolor="#2a2a2a",
               activebackground=BG, font=radio_font).pack(anchor="w", padx=40)

# Hint
tk.Label(main, text="Press Enter to Convert",
         fg="#cfcfcf", bg=BG, font=("Helvetica", 12)).pack(pady=(8, 4))

# Result
label_result = tk.Label(main, text="", fg="#6EE7B7", bg=BG, font=result_font)
label_result.pack(pady=10)

# Enter key -> convert
entry_value.bind("<Return>", lambda e: convert())
entry_value.focus()

root.mainloop()
