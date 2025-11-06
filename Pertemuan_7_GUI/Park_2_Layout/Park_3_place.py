import tkinter as tk
from tkinter import ttk

jendela_1 = tk.Tk() 
jendela_1.title("Contoh dari Layout Place")
jendela_1.geometry("400x500")

tombol_satu = ttk.Button(jendela_1,text="Tombol dari kordinat x=30 , y=50")
tombol_satu.place(x=30,y=50)
tombol_dua = ttk.Button(jendela_1,text="Tombol dari kordinat x=130 , y=150")
tombol_dua.place(x=130,y=150)
jendela_1.mainloop()
