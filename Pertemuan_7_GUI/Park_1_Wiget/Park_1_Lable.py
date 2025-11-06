import tkinter as tk
from tkinter import ttk

jendela_1 = tk.Tk() #ini buat jendela (windows)
jendela_1.title("Contoh dari Label")

lebel_salam = ttk.Label(
    jendela_1, # mau di tampilkan di jendela (windows) mana ?
    text="Selamat datang di GUI (Grafik User Interface)", # menampilkan teks dalam layar
    font=("helvetica",18)
)

# posision
lebel_salam.pack(padx=15,pady=15)
jendela_1.mainloop()
