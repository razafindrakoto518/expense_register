import tkinter as tk
from database import ConnectToDatabase

from tkinter import Label, Entry

root = tk.Tk()
root.title("Expense register")

database = ConnectToDatabase('expense.db')


#database.conn_cursor.execute("""CREATE TABLE depense (
#                             num AUTO_INCREMENT PRIMARY KEY,
#                             date date,
#                             type text,
#                             motif text,
#                             montant float,
#                             id_utilisateur integer,
#                             FOREIGN KEY(id_utilisateur) REFERENCES utilisateur(id)
#                            )""")


#database.conn_cursor.execute("""CREATE TABLE utilisateur (
#                             id AUTO_INCREMENT PRIMARY KEY,
 #                            nom text,
#                             prenom text,
#                            )""")


#database.conn_cursor.execute("""CREATE TABLE compte_utilisateur (
#                             id AUTO_INCREMENT PRIMARY KEY,
#                             mdps text,
#                             email text,
#                             id_utilisateur integer,
#                             FOREIGN KEY(id_utilisateur) REFERENCES utilisateur(id)
#                            )""")


label_1 = Label(root, text="This is the main window")
label_1.pack()

root.mainloop()