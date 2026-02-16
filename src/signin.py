import tkinter as tk

from tkinter import Entry, Label, Button

root = tk.Tk()

root.title("Page de connexion")

label_email = Label(root, text="Email: ")
email = Entry(root)
label_email.pack()
email.pack()


label_mdps = Label(root, text="Mots de passe")
mdps = Entry(root)
label_mdps.pack()
mdps.pack()

btn_connecter = Button(root, text="Se connecter")
btn_connecter.pack()

root.mainloop()