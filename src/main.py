import tkinter as tk
from database import ConnectToDatabase

from tkinter import Entry, Label, OptionMenu, StringVar, messagebox
from tkcalendar import DateEntry

import bcrypt
import re



#Focntion pour hasher le mots de passe
def hash_password(pswd):
    #Codage en utf-8
    mots_de_passe = pswd.encode('utf-8')
    salt = bcrypt.gensalt()
    mdps_hashee = bcrypt.hashpw(mots_de_passe, salt)
    return mdps_hashee


#Focntion pour vérifier si le mots de passe saisi par l'utilisateur est valide
def check_password(pswd):
    #Il doit composé au moins de 8 caractère
    if len(pswd) > 8:
        return True
    messagebox.showerror("Mots de passe invalide", "Mots de passe   >= 8")


#Fonction pour verifier l'email
def check_address_email(a_email):
    #Patterne d'une adresse email en géneral (espression regulière)
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'

    if re.fullmatch(pattern, a_email):
        return True
    messagebox.showerror("Email invalide", "Entre une adresse email valide")


#On initie la connexion à la base de donnée
database = ConnectToDatabase('expense.db')
#Création des tables (dépense, utilisateur et compte_utilisateur) si il n'existe pas encore
database.create_table()






#Classe de base Application
class Application(tk.Tk):
    def __init__(self):
        super().__init__()
        #Titre du feêtre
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

        #On affiche la page de connexion en premier
        self.show_frame("PageConnexion")




    #Méthode pour verifier l'identité des utilisateurs
    def verifier_connexion(self):
        #Récupération des données sur la formulaire de connexion
        #via la méthode get_info de la classe PageConnexion
        data = PageConnexion.get_info(self.frames['PageConnexion'])
        #Extraction des données
        email, mdps_input = data
        #On récuppère le mots de passe correspondant à l'email 
        #saisie par l'utilisateur
        try:
            mdps_stocke = database.conn_cursor.execute("SELECT mdps FROM compte_utilisateur WHERE email = ?", [email]).fetchall()
            #On change l'encodage du mots de passe saisie par l'utilsateur en utf-8
            mdps_input = mdps_input.encode('utf-8')

            #Comparaison du mots de passe saisie par l'utilisateur à celle du stcoké dans la bdd
            #via la fonction checkpw de bcrypt
            if bcrypt.checkpw(mdps_input, mdps_stocke[0][0]):
                PageConnexion.reset_form_connexion(self.frames['PageConnexion'])
                self.show_frame('PagePrincipale')
                return
                #Rédirection vers la page principale
            else:
                #Renvoie erreur
                messagebox.showwarning('Erreur','Mots de passe ou email incorrecte,veuillez réessayer')
        except:
            messagebox.showerror("Informations incorrecte", "Mots de passe ou email incorrecte")

    #Méthode pour ajouter un utilisateur
    def inscrire(self):
        #Extraction des informations
        nom, prenom, email, mdps = PageInscription.get_info_inscription(self.frames['PageInscription'])
        
        #Verifications de la validité de toutes les données
        if isinstance(nom,str) and isinstance(prenom,str) and isinstance(email,str) and isinstance(mdps, str):
            #Vérifier l'addresse email et le mots de passe
            if check_address_email(email) and check_password(mdps):
                #Hashage du mdps
                mdps_hashee = hash_password(mdps)

                #Ajout de l'utilisateur dans la base de données
                ajout_utilisateur = database.conn_cursor.execute("INSERT INTO utilisateur (nom, prenom) VALUES(?,?)", [nom, prenom])
                if ajout_utilisateur:
                    #Enregistrement s'il n'y pas de problème
                    database.connection.commit()
                    #Récupération de l'id de l'utilisateur qu'on vient d'ajouter
                    fetch_user = database.conn_cursor.execute("SELECT id FROM utilisateur WHERE nom = ? and prenom = ?", [nom, prenom])
                    id_user = fetch_user.fetchone()
                    if id_user:
                        try:
                            #Création d'une compte pour l'utilisateur
                            creer_compte = database.conn_cursor.execute("""INSERT INTO  compte_utilisateur(mdps, email, id_utilisateur)
                                                    VALUES (?, ?, ?)""",[mdps_hashee ,email,id_user[0]])
                            creer_compte.fetchone()
                            if creer_compte:
                                database.connection.commit()
                                messagebox.showinfo("Succès", "Utilisateur ajouté")
                                PageInscription.reset_form(self.frames['PageInscription'])
                                self.show_frame(self.frames['PageConnexion'])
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
    

    def reset_form_connexion(self):
        self.email.delete(0, tk.END)
        self.mdps.delete(0, tk.END)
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