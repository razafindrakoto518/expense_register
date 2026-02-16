import tkinter as tk
from tkinter import Label, Entry, OptionMenu, StringVar

from tkcalendar import DateEntry

root = tk.Tk()

options = [
    "Frais",
    "Goûter",
    "Fournitures",
    "Autres"
]

choice = StringVar()
choice.set(options[0])

main_label = Label(root, text="Enregister un dépense")
main_label.pack()

label_type_depense = Label(root, text="Type du depense")
label_type_depense.pack()
type_depense = OptionMenu(root,choice, *options)
type_depense.pack()

label_date = Label(root, text="date")
date_depense = DateEntry(root)
label_date.pack()
date_depense.pack()


label_motif = Label(root, text="Motif")
motif = Entry(root)
label_motif.pack()
motif.pack()

label_montant = Label(root, text="Montant")
montant = Entry(root)
label_montant.pack()
montant.pack()

root.mainloop()