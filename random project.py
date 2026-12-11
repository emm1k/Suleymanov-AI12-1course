import tkinter as tk
import random

window = tk.Tk()
window.title("Interaktive")
window.geometry("800x600")
window.resizable(False, False)
window.config(background="black", padx=26, pady=26)

label = tk.Label(window, text="Текст",
                 font=("Arial", 26),
                 background="black",
                 foreground="white")
label.pack(expand=True)


def click():
    label.config(text="Кнопка нажата!")
    print("Кнопка нажата!")


def reset():
    label.config(text="Текст", background="black", foreground="white")
    window.config(background="black")
    print("Сброс")


colors = ["black", "white", "blue", "red", "yellow", "green", "purple"]


def randomizer():
    number = random.randint(1, 200)
    color_name = random.choice(colors)
    label.config(text=f"Случайное число:{number}")
    window.config(background=color_name)
    label.config(background=color_name)
    print(f"Число:{number}, цвет: {color_name}")


button = tk.Button(window, text="Нажать",
                   font=("Arial", 14),
                   command=click)
button.pack(pady=5)

button1 = tk.Button(window, text="Сброс",
                    font=("Arial", 14),
                    command=reset)
button1.pack(pady=5)

button2 = tk.Button(window, text="Рандом",
                    font=("Arial", 14),
                    command=randomizer)
button2.pack(pady=5)

window.mainloop()
