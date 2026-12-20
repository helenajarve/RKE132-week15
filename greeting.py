import tkinter as tk

root = tk.Tk()
root.title("Greeting")
root.geometry("500x300")
root.grid_columnconfigure(0, weight=1)


def say_hello():
    greeting_label.config(text="Hello, world!")


def greet_user():
    name = name_entry.get()
    greeting_label.config(text=f"Hello, {name}!")


greeting_label = tk.Label(root, text="Welcome!")
greeting_label.grid(row=0, column=0, pady=10)

hello_button = tk.Button(root, text="Say Hello", command=say_hello)
hello_button.grid(row=1, column=0, pady=10)

name_entry = tk.Entry(root, width=30)
name_entry.grid(row=2, column=0, pady=10)

greet_button = tk.Button(root, text="Greet Me", command=greet_user)
greet_button.grid(row=3, column=0, pady=10)

root.mainloop()