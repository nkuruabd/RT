import tkinter as tk
from tkinter import ttk 

fenetre = tk.Tk()
fenetre.title("Placement des widgets")
fenetre.geometry("640x480")

frm = ttk.Frame(fenetre)
frm.grid()


texte1 = ttk.Label(fenetre,text = "Essai de placement de text")
texte1.grid(column = 0, row = 1, padx = 10)

texte2 = ttk.Label(frm,text = "Nouvelle essai de placement de text")
texte2.grid(column = 0, row = 2, padx = 10)

def action():
    reponse = ttk.Label(frm,text = "Vous avez cliqué")
    reponse.grid(column = 2, row = 3, padx = 10)

bonton1 = ttk.Button(frm,text = "Cliquez", command = action)
bonton1.grid(column = 2, row = 4, padx = 10)

zone1 = ttk.Entry(frm)
zone1.grid(column = 2, row = 5, padx = 10)

def valid():
    affiche = ttk.Label(frm, text = float(zone1.get())+15)
    affiche.grid(column = 6, row = 6, padx = 10)

bonton2 = ttk.Button(frm, text = "Validez",command = valid)
bonton2.grid(column = 6, row = 7, padx = 10)



fenetre.mainloop()