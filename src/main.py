import tkinter as tk
from database import ConnectToDatabase

from tkinter import Entry, Label, OptionMenu, StringVar, messagebox
from tkcalendar import DateEntry

import hashlib
import re

def hash_password(pswd):
    m = hashlib.sha256()
    m.update(b"{pswd}")
    return m.hexdigest()

def check_password(pswd):
    if len(pswd) > 8:
        return True
    messagebox.showerror("Mots de passe invalide", "Mots de passe   >= 8")



def check_address_email(a_email):
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'

    if re.fullmatch(pattern, a_email):
        return True
    messagebox.showerror("Email invalide", "Entre une adresse email valide")



database = ConnectToDatabase('expense.db')
database.create_table()

class Application(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Ma Super App")
        self.geometry("400x300")

        # Le conteneur qui va accueillir toutes les "pages"
        container = tk.Frame(self)
        container.pack(fill="both", expand=True)

        self.frames = {}

        # On définit les pages à créer
        for F in (PageConnexion, PageInscription,PageEnregistrementDepense,PagePrincipale):
            page_name = F.__name__
            frame = F(parent=container, controller=self)
            self.frames[page_name] = frame
            # On les place toutes au même endroit (superposées)
            frame.grid(row=0, column=0, sticky="nsew")

        self.show_frame("PageConnexion")





    def verifier_connexion(self):
        data = PageConnexion.get_info(self.frames['PageConnexion'])
        email, mdps = data
        if email == 'test@gmail.com' and mdps == "1234":
            self.show_frame('PagePrincipale')
        else:
            print("Informations incorrecte")


    def inscrire(self):
        nom, prenom, email, mdps = PageInscription.get_info_inscription(self.frames['PageInscription'])
        
        if isinstance(nom,str) and isinstance(prenom,str) and isinstance(email,str) and isinstance(mdps, str):
            if check_address_email(email) and check_password(mdps):
                mdps = hash_password(mdps)
        

                ajout_utilisateur = database.conn_cursor.execute("INSERT INTO utilisateur (nom, prenom) VALUES(?,?)", [nom, prenom])
                if ajout_utilisateur:
                    database.connection.commit()
                    fetch_user = database.conn_cursor.execute("SELECT id FROM utilisateur WHERE nom = ? and prenom = ?", [nom, prenom])
                    id_user = fetch_user.fetchone()
                    if id_user:
                        try:
                            creer_compte = database.conn_cursor.execute("""INSERT INTO  compte_utilisateur(mdps, email, id_utilisateur)
                                                    VALUES (?, ?, ?)""",[mdps ,email,id_user[0]])
                            creer_compte.fetchone()
                            if creer_compte:
                                database.connection.commit()
                                messagebox.showinfo("Succès", "Utilisateur ajouté")
                                PageInscription.reset_form(self.frames['PageInscription'])
                                return
                            else:
                                messagebox.showerror("Erreur","Erreur lors du création du compte")
                        except:
                            messagebox.showwarning("Test", "Vous ne pouvez plus utilisé cette email")
                        
        else:
            messagebox.showwarning("Erreur","Entrer une chaine de caractère")


    def enregister_depense(self):
        date, type_depense, motif, montant =  PageEnregistrementDepense.get_info_depense(self.frames['PageEnregistrementDepense'])
        print(date, type_depense, motif, float(montant))
    

    def show_frame(self, page_name):
        '''Affiche une frame pour le nom de page donné'''
        print("Frames ",self.frames)
        frame = self.frames[page_name]
        frame.tkraise() # C'est ici que la magie opère

class PageConnexion(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent, bg="#f0f0f0")
        label = tk.Label(self, text="Connexion", font=("Arial", 14))
        label.pack(pady=20)

        label_email = Label(self, text="Email: ")
        self.email = Entry(self)
        label_email.pack()
        self.email.pack()


        label_mdps = Label(self, text="Mots de passe")
        self.mdps = Entry(self)
        label_mdps.pack()
        self.mdps.pack()

       

        button = tk.Button(self, text="Se connecter",
                           command=lambda: controller.verifier_connexion())
        button.pack()


        button_inscription = tk.Button(self, text="Créer un compte", command=lambda: controller.show_frame("PageInscription"))
        button_inscription.pack()



    def get_info(self):
        return self.email.get(), self.mdps.get()
    

class PageInscription(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent, bg="#d0d0d0")

        label_nom = Label(self, text="Nom")
        self.nom = Entry(self)
        label_nom.pack()
        self.nom.pack()

        label_prenom = Label(self, text="Prénoms")
        self.prenom = Entry(self)
        label_prenom.pack()
        self.prenom.pack()


        label_email = Label(self, text="Email: ")
        self.email = Entry(self)
        label_email.pack()
        self.email.pack()


        label_mdps = Label(self, text="Mots de passe")
        self.mdps = Entry(self)
        label_mdps.pack()
        self.mdps.pack()

        btn_valider = tk.Button(self, text="S'inscrire", command=lambda: controller.inscrire())
        btn_valider.pack()


    def get_info_inscription(self):
        return self.nom.get(), self.prenom.get(), self.email.get(), self.mdps.get()


    def reset_form(self):
        self.nom.delete(0, tk.END)
        self.prenom.delete(0, tk.END)
        self.email.delete(0, tk.END)
        self.mdps.delete(0, tk.END)

class PageEnregistrementDepense(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent, bg="#d0d0d0")



        options = [
            "Frais",
            "Goûter",
            "Fournitures",
            "Autres"
        ]

        self.choice = StringVar()
        self.choice.set(options[0])

        #self.date = StringVar()

        main_label = Label(self, text="Enregister un dépense")
        main_label.pack()

        label_type_depense = Label(self, text="Type du depense: ")
        label_type_depense.pack()
        type_depense = OptionMenu(self,self.choice, *options)
        type_depense.pack()

        label_date = Label(self, text="Date: ")
        self.date_depense = DateEntry(self)
        label_date.pack()
        self.date_depense.pack()


        label_motif = Label(self, text="Motif: ")
        self.motif = Entry(self)
        label_motif.pack()
        self.motif.pack()

        label_montant = Label(self, text="Montant: ")
        self.montant = Entry(self)
        label_montant.pack()
        self.montant.pack()


        btn_enregistrer = tk.Button(self, text="Enregistrer", command=lambda: controller.enregister_depense())
        btn_enregistrer.pack()


        button = tk.Button(self, text="Se deconnecter",
                           command=lambda: controller.show_frame("PageConnexion"))
        button.pack()

    def get_info_depense(self):
        return self.choice.get(), self.date_depense.get(), self.motif.get(), self.montant.get()

class PagePrincipale(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent, bg="#d0d0d0")
        label = tk.Label(self, text="Page principale", font=("Arial", 14))
        label.pack(pady=20)

        button = tk.Button(self, text="Se deconnecter",
                           command=lambda: controller.show_frame("PageConnexion"))
        button.pack()

        btn_enr_depense = tk.Button(self, text="Enregistrement du dépense", command=lambda: controller.show_frame("PageEnregistrementDepense"))
        btn_enr_depense.pack()

if __name__ == "__main__":
    app = Application()
    app.mainloop()