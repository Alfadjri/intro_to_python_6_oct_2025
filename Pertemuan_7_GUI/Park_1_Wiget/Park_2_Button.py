import tkinter as tk
from tkinter import ttk

def salam():
    print("Selamat datang di button")

jendela_1 = tk.Tk() 
jendela_1.title("Contoh dari Button")

btn_panggil = ttk.Button(
    jendela_1,
    text="Click di sini",
    command=salam
)
btn_panggil.pack(padx=15,pady=15)

jendela_1.mainloop()
