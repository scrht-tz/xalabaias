import os
import sys

import discord as dc
import asyncio

import guilds as gd

from chatterbot

root = os.path.dirname(__file__)

chat = ChatBot('xalabaias', os.path.join(root, "dbs/dbChatBot.db"))


class Client(dc.Client):
    prefix = "x!"
    guildsCu = {}

    async def on_ready(self):
        print(f"{str(self.user)} ta onlaine")
        
        for g in self.guilds:
            gd.checkRegister(g.name, g.id)
            self.guildsCu[g.id] = {"name": g.name, 
                                "premium": gd.checkPremium(g.id),
                                "cvrs": False}
        print(self.guildsCu)

    async def on_message(self, msg: dc.Message):
        if msg.author.id != self.user.id:
            #comandos boiola
            if msg.content.startswith(self.prefix) and not self.guildsCu[msg.guild.id]['cvrs']: #dai é um comando e nao ta conversando
                #lista imensa de ifs pq eu sou burro
                if 'ping' in msg.content:
                    await msg.channel.send(f"O ping é {round(self.latency*1000, 2)}")

                
                if any(c in msg.content for c in ['help', 'ajuda']):
                    embed=dc.Embed(title="Ajuda", description="Comandos e a descrição de cada um:", color=0xff0000)
                    embed.add_field(name="xa!conversar", value="Converse com o xalabaias", inline=False)
                    embed.add_field(name="xa!random", value="add: Adiciona os arquivos enviados\nsend: Envia um arquivo aleatório", inline=True)
                    embed.add_field(name="xa!pararconversa", value="Para a conversa com o xalabaias", inline=True)
                    embed.add_field(name="xa!help ou xa!ajuda", value="Mostra os comandos", inline=True)
                    embed.set_footer(text="tzk", icon_url="https://i.ytimg.com/vi/63j02JpGHf4/hqdefault.jpg?v=67745faa")
                    await msg.channel.send(embed=embed)

                if 'conversar' in msg.content:
                    if not self.guildsCu[msg.guild.id]['cvrs']:
                        self.guildsCu[msg.guild.id]['cvrs'] = True
                    await msg.channel.send(f"Ativei o módulo do chatbot!\nAVISO: é crucial que as próximas mensagens não tenham o prefixo {self.prefix} para funcionar corretamente.")
            
            
            #CONVERSANNNN
            if not msg.content.startswith(self.prefix) and self.guildsCu[msg.guild.id]['cvrs']: # modo da CONVERSAAAANnnn
                await msg.channel.send(chat.get_response(msg.content.lower(), msg.author.id))
            
                
                

if __name__ == "__main__":
    i = dc.Intents.default()
    i.message_content=True
    c = Client(intents=i)
    with open('token', 'r') as f:
        token = f.read()
    asyncio.run(c.run(token))
