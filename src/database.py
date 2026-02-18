import sqlite3


class ConnectToDatabase:
    def __init__(self,name):
        try:
            self.connection = sqlite3.connect(name)
            self.conn_cursor = self.connection.cursor()
        except Exception as e:
           return False

    def create_table(self):
        try:
            check_depense = self.conn_cursor.execute("SELECT * FROM depense")
            check_depense.fetchall()
        except:
            self.conn_cursor.execute("""CREATE TABLE depense (
                             num INTEGER PRIMARY KEY AUTOINCREMENT,
                             date DATE NOT NULL,
                             motif TEXT NOT NULL,
                             montant FLOAT NOT NULL,
                             id_utilisateur INTEGER,
                             FOREIGN KEY(id_utilisateur) REFERENCES utilisateur(id)
                            )""")

        try:
            check_utilisateur = self.conn_cursor.execute("SELECT * FROM utilisateur")
            check_utilisateur.fetchall()
            
        except:
            self.conn_cursor.execute("""CREATE TABLE utilisateur (
                            id INTEGER PRIMARY KEY AUTOINCREMENT,
                            nom TEXT NOT NULL,
                            prenom TEXT,
                            est_connectee BOOLEAN DEFAULT 0
                            )""")
    

        try:
            check_compte_utilisateur = self.conn_cursor.execute("SELECT * FROM compte_utilisateur")
            check_compte_utilisateur.fetchall()
        
        except:
            self.conn_cursor.execute("""CREATE TABLE compte_utilisateur (
                             id INTEGER PRIMARY KEY AUTOINCREMENT,
                             mdps TEXT NOT NULL,
                             email text UNIQUE NOT NULL,
                             id_utilisateur INTEGER,
                             FOREIGN KEY(id_utilisateur) REFERENCES utilisateur(id)
                            )""")

    def lister_depense(self,user_id):
        depenses = self.conn_cursor.execute("""SELECT * FROM depense WHERE id_utilisateur = ?""", [user_id])
        print(depenses)

    