import sqlite3
import os
import logging

l = logging.Logger("log")

root = os.path.dirname(__file__)
dbs = ["guild", "user"]


class DataBase:

    def __init__(self, file: os.PathLike):
        self.file = file
        self.opencon()

    def run(self, command):
        self.cur.execute(command)
        self.con.commit()

    def fetch1Result(self, command):
        r = self.cur.execute(command)
        self.con.commit()
        return r.fetchone()
    def fetch_Result(self, command):
        r = self.cur.execute(command)
        self.con.commit()
        return r.fetchall()

    def opencon(self):
        self.con = sqlite3.connect(self.file)
        self.cur = self.con.cursor()

    def closecon(self):
        self.con.close()
    
    def addColumn(self, tableName, columnName):
        self.run(f"ALTER TABLE {tableName} ADD COLUMN {columnName}")

def setup():
    p = os.path.join(root, "dbs", "databaseoficial.db")
    if os.path.exists(p):
        os.remove(p)
    with open(p, "w"):
        pass
    db = DataBase(p) 
    for d in dbs:
        db.run(f"CREATE TABLE {d}s(name, id, premium)")   
    return db

if __name__ == "__main__":
    d=DataBase(os.path.join(root, "dbs", "databaseoficial.db"))

    print("SEJA BEM VINDO À CENTRAL DE COMANDO CU \n\n")
    while True:
        comando = input("Rodar comando sql: ")
        if comando in ["\x18", "exit", "sair"]:
            d.closecon()
            exit()
        print(d.fetch1Result(comando))