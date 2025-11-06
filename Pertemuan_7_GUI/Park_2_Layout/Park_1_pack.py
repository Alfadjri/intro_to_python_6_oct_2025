import tkinter as tk
from tkinter import ttk

jendela_1 = tk.Tk() 
jendela_1.title("Contoh dari Layout Pack")

ttk.Label(jendela_1,text="Banjar 1").pack()
ttk.Button(jendela_1,text="Banjar 2").pack()
ttk.Label(jendela_1,text="Banjar 3 ").pack(padx=50,pady=50)

jendela_1.mainloop()
