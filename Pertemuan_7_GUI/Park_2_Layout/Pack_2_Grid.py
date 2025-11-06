import tkinter as tk
from tkinter import ttk

jendela_1 = tk.Tk() 
jendela_1.title("Contoh dari Layout Grid")

ttk.Label(jendela_1,text="username:").grid(row=0,column=0,sticky="w",padx=15,pady=15)
ttk.Entry(jendela_1).grid(row=0,column=1,padx=15,pady=15)
ttk.Label(jendela_1,text="Password:").grid(row=1,column=0,sticky="w",padx=15,pady=15)
ttk.Entry(jendela_1).grid(row=1,column=1,padx=15,pady=15)
jendela_1.mainloop()
