import tkinter as tk
from tkinter import ttk

def cetak_pesan():
    value = username.get() #untuk mengambil inputan dari variabel username
    print(f"Username : {value}")

jendela_1 = tk.Tk() 
jendela_1.title("Contoh dari Entry")

username = ttk.Entry(jendela_1,width=30)
username.pack(padx=15,pady=15)

btn_save = ttk.Button(jendela_1,text="Save me !",command=cetak_pesan)
btn_save.pack(padx=15,pady=15)
jendela_1.mainloop()
