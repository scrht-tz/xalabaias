import os
import sys
import random

import discord as dc
import asyncio

import datetime

import guilds as gd


from chatterbot import ChatBot
from chatterbot.conversation import Statement

#from spacy.cli import download
#download('pt_core_news_sm')

root = os.path.dirname(__file__)



chat = ChatBot('xalabaias')


class Client(dc.Client):
    prefix = "x!"
    guildsCu = {}

    async def on_ready(self):
        print(f"{str(self.user)} ta onlaine")
        
        for g in self.guilds:
            r = gd.checkRegister(g.name, g.id)
            if r: print(r)
            self.guildsCu[g.id] = {"name": g.name, 
                                "premium": gd.checkPremium(g.id),
                                "cvrs": False,
                                "cvrsChannel": gd.check(g.id, "conversa"),
                                "msgsfodasChannel": gd.check(g.id, "msgsfodas")}


        #SEXTA FEIRAAA // QUINTA FEIRAA / QUARTA FEIRAA
        
    async def on_guild_join(self, guild: dc.Guild):
        pass

    async def on_member_join(self, member: dc.Member):
        if gd.checkWelcome(member.guild.id):
            channel = self.get_channel(gd.checkWelcome(member.guild.id))
            channel.send(f'Seja bem vindo {member}!')
        
    async def on_raw_reaction_add(self, r: dc.RawReactionActionEvent):
        
        channel = self.get_channel(r.channel_id)
        msg: dc.Message = await channel.fetch_message(r.message_id)

        print(r.emoji,gd.check(r.guild_id, "msgsfodas"))
        if r.emoji == "⭐" and gd.check(r.guild_id, "msgsfodas") and r.event_type == 'REACTION_ADD':
            embed=dc.Embed(title="usuario", description="mensagem")
            embed.add_field(name="anexo", value="nexo exo", inline=False)
            await self.get_channel(gd.check(r.guild_id, "msgsfodas")).send(embed=embed)

    async def on_message(self, msg: dc.Message):

        if msg.author.id != self.user.id:
            #comandos boiola
            if msg.content.lower().startswith(self.prefix): #dai é um comando
                #lista imensa de ifs pq eu sou burro

                #comandos pra bemvindo pa
                if 'ping' in msg.content.lower():
                    await msg.channel.send(f"O ping é {round(self.latency*1000, 2)}")

                if self.user.mentioned_in(msg): # se vc mencionar o bot
                    await msg.channel.send("Olá! Use o comando x!help para conhecer meus comandos.")
                
                #comando de ajuda
                if any(c in msg.content.lower() for c in ['help', 'ajuda', 'h']):
                    embed=dc.Embed(title="Ajuda", description="Comandos e a descrição de cada um:", color=0xff0000)
                    embed.add_field(name=f"{self.prefix}conversar", value="Converse com o xalabaias", inline=False)
                    embed.add_field(name="xa!random", value="add: Adiciona os arquivos enviados\nsend: Envia um arquivo aleatório", inline=True)
                    embed.add_field(name="xa!pararconversa", value="Para a conversa com o xalabaias", inline=True)
                    embed.add_field(name="xa!help ou xa!ajuda", value="Mostra os comandos", inline=True)
                    embed.set_footer(text="tzk", icon_url="https://i.ytimg.com/vi/63j02JpGHf4/hqdefault.jpg?v=67745faa")
                    await msg.channel.send(embed=embed)

                #comando do random PIKA
                if "random" in msg.content.lower():
                    cmnd = msg.content.lower().replace(f"{self.prefix}random", '').strip()
                    if cmnd[0:4] == "add":
                        if len(msg.attachments) == 0:
                            await msg.channel.send("EU vou salvar o que porra")
                        else:
                            for atch in msg.attachments:
                                if any(c in atch.content_type for c in ['video', 'audio', 'image']):
                                    await atch.save(os.path.join(root, "assets/random", atch.filename))
                                    await msg.channel.send(f'Arquivo {atch.filename} salvo.')
                    elif cmnd[0:5] == "send":
                        files = os.listdir(os.path.join(root, 'assets', 'random'))
                        escolhido = random.randint(0,len(files)-1) # numero aleatorio pra escolher o arquivod
                        await msg.channel.send(file=dc.File(os.path.join(root, "assets/random", files[escolhido])))
                    else:
                        await msg.channel.send("Tem que escolher po, se é pra mandar ou pra adicionar algum arquivo man")

                if "reset" in msg.content.lower() and msg.author.id == 1109483285580619806: #se eu resetar
                    pyt = sys.executable
                    os.execv(pyt, ['python'] +sys.argv)
                
                if 'conversar' in msg.content.lower():
                    if not self.guildsCu[msg.guild.id]['cvrs']:
                        self.guildsCu[msg.guild.id]['cvrs'] = True
                        await msg.channel.send(f"Ativei o módulo do chatbot!\nAVISO: é crucial que as próximas mensagens não tenham o prefixo {self.prefix} para funcionar corretamente.")
                    else:
                        await msg.channel.send("vc tem problema parceiro? to falando ja")

                if 'pararconversa' in msg.content.lower():
                    if self.guildsCu[msg.guild.id]['cvrs']:
                        self.guildsCu[msg.guild.id]['cvrs'] = False
                        await msg.channel.send("Desativei o módulo do chatbot!")
                    else:
                        await msg.channel.send("tem que começar a falar antes")

                if 'voz' in msg.content.lower():
                    cmnd = msg.content.lower().replace(f"{self.prefix}voice", '').strip()
                    vc: dc.VoiceChannel = msg.author.voice.channel
                    vclient = None
                    for n in range(0,len(self.voice_clients)):
                        if self.voice_clients[n].channel == vc:
                            vclient = self.voice_clients[n]
                    print(cmnd[0:8], cmnd)

                    if 'entrar' in cmnd:
                        vclient = await vc.connect()
                        await msg.channel.send('Entrei na call')

                    if 'sair' in cmnd:
                        await msg.guild.voice_client.disconnect()
                        await msg.channel.send('Sai da call')
                    
                    if 'tocar' in cmnd:
                        response = ""
                        if not vclient:
                            vclient = await vc.connect()
                            response += 'Entrei na call, '
                        if len(msg.attachments)==0:
                            response += 'Falta um áudio né gatinho'
                        if len(msg.attachments) == 1 and 'audio' in msg.attachments[0].content_type:
                            audio = dc.FFmpegPCMAudio(source=msg.attachments[0].url)
                            await vclient.play(source=audio)
                            response += 'To tocando o áudio'
                        await msg.channel.send(response.capitalize())
                    
                    if 'enableTTS' in cmnd:
                        pass



                        

                #CONFIGURAÇÃO PA

                if 'config' in msg.content.lower():
                    cmnd = msg.content.lower().replace(f"{self.prefix}config", '').strip()

                    if "welcome" in cmnd[0:8]:
                        if cmnd[10:len(cmnd)-1].isdigit():
                            gd.defineWelcome(msg.guild.id, cmnd[10:len(cmnd)-1])
                        else:
                            await msg.channel.send("Precisa marcar o canal ne paizao")
                    if "conversa" in cmnd[0:9]:
                        if cmnd[11:len(cmnd)-1].isdigit():
                            gd.define(msg.guild.id, cmnd[10:len(cmnd)-1], "conversa")
                        else:
                            await msg.channel.send("Precisa marcar o canal ne paizao")
                    if "msgsfodas" in cmnd[0:9]:
                        if cmnd[12:len(cmnd)-1].isdigit():
                            gd.define(msg.guild.id, cmnd[12:len(cmnd)-1], "msgsfodas")
                    else:
                        await msg.channel.send("Precisa coisar direito ne paizao")
                    if cmnd in [None, '']:
                        embed=dc.Embed(title="Configs", color=0xa51d2d)
                        embed.add_field(name="Canal de Boas Vindas", value="Defina o canal de boas vindas usando x!config welcome #seucanal-baitola", inline=False)
                        embed.add_field(name="a", value="b", inline=True)
                        await msg.channel.send(embed=embed)



            #CONVERSANNNN
            if not msg.content.lower().startswith(self.prefix) and self.guildsCu[msg.guild.id]['cvrs']: # modo da CONVERSAAAANnnn
                if (self.guildsCu[msg.guild.id]['cvrsChannel'] and msg.channel == self.guildsCu[msg.guild.id]['cvrsChannel']) or not self.guildsCu[msg.guild.id]['cvrsChannel']:
                    response = chat.get_response(msg.content.lower())
                    await msg.channel.send(f"{response} [{response.confidence}]")
                else:
                    await msg.channel.send(f"Você nao tá falando no canal certo! <#{self.guildsCu[msg.guild.id]['cvrsChannel']}>")
                
            
                
                

if __name__ == "__main__":
    i = dc.Intents.default()
    i.message_content=True
    i.members = True
    i.reactions = True
    i.voice_states=True
    c = Client(intents=i)
    with open('token', 'r') as f:
        token = f.read()
    asyncio.run(c.run(token))
