import tkinter as tk

from tkinter import Entry, Label, Button

def page_suivante(page):
    page.tkraise()





root = tk.Tk()

root.title("Page de connexion")


container = tk.Frame(root)
container.pack()

page_connexion = tk.Frame(container, bg="#2c3e50")
page_connexion.pack() 

label_email = Label(page_connexion, text="Email: ")
email = Entry(page_connexion)
label_email.pack()
email.pack()


label_mdps = Label(page_connexion, text="Mots de passe")
mdps = Entry(root)
label_mdps.pack()
mdps.pack()

btn_connecter = Button(page_connexion, text="Se connecter",command=lambda: page_suivante(page_principale))
btn_connecter.pack()



page_principale = tk.Frame(container, bg="#ecF0f1")
page_principale.pack()

label_1 = Label(page_principale, text="This is the main window")
label_1.pack()


page_suivante(page_connexion)

root.mainloop()