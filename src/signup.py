import tkinter as tk

from tkinter import Entry, Label, Button

root = tk.Tk()

root.title("Créer un compte")

label_nom = Label(root, text="Nom")
nom = Entry(root)
label_nom.pack()
nom.pack()

label_prenom = Label(root, text="Prénoms")
prenom = Entry(root)
label_prenom.pack()
prenom.pack()


label_email = Label(root, text="Email: ")
email = Entry(root)
label_email.pack()
email.pack()


label_mdps = Label(root, text="Mots de passe")
mdps = Entry(root)
label_mdps.pack()
mdps.pack()

btn_valider = Button(root, text="S'inscrire")
btn_valider.pack()

root.mainloop()