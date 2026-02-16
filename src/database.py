import sqlite3


class ConnectToDatabase:
    def __init__(self,name):
        try:
            self.connection = sqlite3.connect(name)
            self.conn_cursor = self.connection.cursor()
        except Exception as e:
           return False

        

    