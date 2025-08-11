"""
I wanted to make some form applications, and chose to learn customtkinter.
This code follows the GridSystem tutorial:
    https://customtkinter.tomschimansky.com/tutorial/grid-system
"""

import customtkinter

def button_callback():
    print("button pressed")

app = customtkinter.CTk()
app.title("my app")
app.geometry("400x150")
app.grid_columnconfigure((0,1), weight=1) # always use grid_rowconfigure()

button = customtkinter.CTkButton(app, text="my button", command=button_callback)

# Sticky = North, South, West, East: use first letter in lowercase
button.grid(row=0, column=0, padx=20, pady=20, sticky="ew", columnspan=2) # sticky expands to form



# check boxes
checkbox_1 = customtkinter.CTkCheckBox(app, text="checkbox 1")
checkbox_1.grid(row=1, column=0, padx=20, pady=(0, 20), sticky="w")
checkbox_2 = customtkinter.CTkCheckBox(app, text="checkbox 2")
checkbox_2.grid(row=1, column=1, padx=20, pady=(0, 20), sticky="w")

# Equally space the checkboxes we also need to give both columns an equal weight.

app.mainloop()