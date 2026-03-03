import tkinter as tk

# Create main window
root = tk.Tk()
root.title("Background Color Toggle")
root.geometry("400x300")

# Set initial background color
root.configure(bg="green")

# Variable to track current color
is_red = False


# Function to toggle background color
def change_color():
    global is_red

    if is_red:
        root.configure(bg="green")
        is_red = False
    else:
        root.configure(bg="red")
        is_red = True


# Create button
toggle_button = tk.Button(
    root,
    text="Change Background Color",
    command=change_color,
    font=("Arial", 12)
)

toggle_button.pack(pady=100)

# Run the GUI
root.mainloop()