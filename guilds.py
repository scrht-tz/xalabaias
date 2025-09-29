import discord as dc
import sqlite3

from database import *

root = os.path.dirname(__file__)

guildDB= DataBase(os.path.join(root, "dbs/databaseoficial.db"))


def checkRegister(guildName, guildID: int):
    r = guildDB.fetch1Result("SELECT id FROM guilds")
    print(r)
    if r is None or (not guildID in r):
        guildDB.run(f"INSERT INTO guilds VALUES ('{guildName}', {guildID}, 'false', 'None', 'None', 'None')")
        return f"Registrado {guildName}: {guildID}, 'false', 'None', 'None', 'None'"

def checkPremium(guildID: int):
    r = guildDB.run(f"SELECT premium FROM guilds WHERE id = {guildID}")
    if not r is None:
        return r

def checkWelcome(guildID: int):
    r = guildDB.run(f"SELECT welcome FROM guilds WHERE id = {guildID}")
    return r

def defineWelcome(guildID: int, channelID: int):
    r = guildDB.run(f"UPDATE guilds SET welcome={channelID} WHERE id = {guildID}")
    return r

def check(guildID:int, column: str):
    r = guildDB.run(f"SELECT {column} FROM guilds WHERE id = {guildID}")
    return r


def define(guildID: int, channelID: int, column: str):
    print(f"UPDATE guilds SET {column}={channelID} WHERE id = {guildID}")
    r = guildDB.run(f"UPDATE guilds SET {column}={channelID} WHERE id = {guildID}")
    return r
