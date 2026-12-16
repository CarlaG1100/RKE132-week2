
import tkinter as tk


def hello_world():
    label.config(text="Hello, world!")


def greet_user():
    name = entry.get()
    label.config(text=f"Hello, {name}!")


window = tk.Tk()
window.title("Greeting")
window.geometry("300x300")

label = tk.Label(window, text="nothing to see here yet")
label.grid(row=0, column=0)

button = tk.Button(window, text="Click me", command=hello_world)
button.grid(row=1, column=0)

entry = tk.Entry(window)
entry.grid(row=2, column=0)

greet_button = tk.Button(window, text="Greet me", command=greet_user)
greet_button.grid(row=3, column=0)

window.mainloop()
