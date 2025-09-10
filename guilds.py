import discord as dc
import sqlite3

from database import *

root = os.path.dirname(__file__)

guildDB= DataBase(os.path.join(root, "dbs/databaseoficial.db"))


def checkRegister(guildName, guildID: int):
    r = guildDB.run("SELECT id FROM guilds")
    if r is None or (not guildID in r):
        guildDB.run(f"INSERT INTO guilds VALUES ('{guildName}', {guildID}, 'false')")

def checkPremium(guildID: int):
    r = guildDB.run(f"SELECT premium FROM guilds WHERE id = {guildID}")
    if not r is None:
        return r