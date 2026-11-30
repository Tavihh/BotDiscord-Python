import discord
from discord import app_commands
from discord.ext import commands
from random import randint, choice
from yt_dlp import YoutubeDL
from Clases.ServerConfig import ServerConfig
from utils.verificaBot import verificaBot
import json

import os
from dotenv import load_dotenv
load_dotenv()

BOT = os.getenv('BOT')

class Commands(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @app_commands.command(name="ping", description="Testa a latência do bot")
    async def ping(self, interaction: discord.Interaction):
        await interaction.response.send_message(f"🏓 Pong! Latência: {round(self.bot.latency * 1000)}ms")

    @app_commands.command(name =f'{BOT}',description=f'Teste se o {BOT.title()} está On')
    async def hello(self, interaction: discord.Interaction):
        await interaction.response.send_message(f'Hey {interaction.user.global_name}, Estou Funcionando!',delete_after=15)
        
    @app_commands.command(name='fale', description='Falarei oque você quiser no chat')
    @app_commands.describe(oque_dizer = 'Oque eu deveria dizer?')
    async def dig(self, interaction: discord.Interaction,oque_dizer:str):
        #Codigo falando oque o User disse
        await interaction.response.send_message('Mensagem Enviada!',ephemeral=True)
        await interaction.channel.send(f'{oque_dizer}')
        await interaction.delete_original_response()

    @app_commands.command(name='link', description='Entre na minha comunidade do discord!')
    async def link(self, interaction: discord.Interaction):
        channel = await interaction.user.create_dm()
        link_server = os.getenv('LINK_SERVER')
        await channel.send(f'Entre no meu server:  https://discord.gg/{link_server}')
        await interaction.response.send_message('Dm enviada!',delete_after=15)

    @app_commands.command(name='abrace', description='Abraçe algúem')
    @app_commands.describe(quem = 'Quem você quer abraçar??')
    async def abrace(self, interaction: discord.Interaction, quem:discord.Member):
        # Verifica o status do BOT
        if not await verificaBot(self.bot, interaction, quem):
            return

        # Escolhe um GIF aleatório para o Abraco
        with open('utils/gifs.json', 'r') as f:
            gifLinks = json.load(f)['abraco']
        gif = choice(gifLinks)

        # Função para o botão de retribuir
        async def retribuir(interact:discord.Interaction):
            # verifica quem clicou no botao
            if interact.user.id != quem.id:
                await interact.response.send_message('Eii, isso não é para você!',ephemeral=True,delete_after=5)
            else:
                # escolhe o GIF e monta o embed
                gif = choice(list(gifLinks))
                embed = discord.Embed(title=f'{interact.user.global_name} Abracou {quem.global_name}', color=0xFF00FF)
                embed.set_image(url=gif)
                await interact.response.send_message(embed=embed,delete_after=10)

        # Embed do Abraco
        embed = discord.Embed(title=f'{interaction.user.global_name} Abracou {quem.global_name}', color=0xFF00FF)
        embed.set_image(url=gif)

        # botao de retribuir
        view = discord.ui.View()
        btn = discord.ui.Button(label='Retribuir', style=discord.ButtonStyle.red)
        view.add_item(btn)
        btn.callback = retribuir

        # envia o embed com o botão
        await interaction.response.send_message(embed=embed, view=view, delete_after=10)

    @app_commands.command(name='pvp', description='Faça um PVP com alguém')
    @app_commands.describe(quem = 'Contra quem você quer lutar?')
    async def pvp(self, interaction: discord.Interaction, quem:discord.Member):
        # Verifica o status do BOT
        if not await verificaBot(self.bot, interaction, quem):
            return

        # Verifica quem ganhou
        jogadores = [interaction.user,quem]
        ganhador = choice(jogadores)

        # Escolhe um GIF aleatório para o PVP
        with open('utils/gifs.json', 'r') as f:
            gifLinks = json.load(f)['luta']
        gif = choice(gifLinks)

        # Enviando o Embed do PVP
        embed = discord.Embed(title=f'PVP: {interaction.user.global_name} VS {quem.global_name}', color=0xFF00FF)
        embed.set_image(url=gif)
        await interaction.response.send_message(embed=embed,delete_after=10)

        # Função para o botão de revanche
        async def revanche(interact:discord.Interaction):
            # verifica quem clicou no botao
            jogadores =[ interact.user,quem]
            if interact.user.id != jogadores[0].id and interact.user.id != jogadores[1].id:
                await interact.response.send_message('Eii, isso não é para você!',ephemeral=True,delete_after=5)
            else:
                # escolhe o GIF e monta o embed
                gif = choice(list(gifLinks))
                embed = discord.Embed(title=f'PVP: { interact.user.global_name} VS {quem.global_name}', color=0xFF00FF)
                embed.set_image(url=gif)
                await interact.response.send_message(embed=embed,delete_after=10)

                #Sorteia o Ganhador
                ganhador = choice(jogadores)
                await interact.channel.send(f'{ganhador.global_name} Ganhou!',delete_after=10)

        # botao de revanche
        view = discord.ui.View()
        btn = discord.ui.Button(label='Revanche', style=discord.ButtonStyle.red)
        view.add_item(btn)
        btn.callback = revanche
        # Envia o ganhador
        await interaction.channel.send(f'{ganhador.global_name} Ganhou!!',view=view,delete_after=10)

    @app_commands.command(name='beijar', description='Beije alguém')
    @app_commands.describe(quem = 'Quem você quer beijar??')
    async def beijar(self, interaction: discord.Interaction, quem:discord.Member):
        # Verifica o status do BOT
        if not await verificaBot(self.bot, interaction, quem):
            return

        # Escolhe um GIF aleatório para o Beijo
        with open('utils/gifs.json', 'r') as f:
            gifLinks = json.load(f)['beijar']
        gif = choice(gifLinks)

        # Função para o botão de retribuir
        async def retribuir(interact:discord.Interaction):
            # verifica quem clicou no botao
            if interact.user.id != quem.id:
                await interact.response.send_message('Eii, isso não é para você!',ephemeral=True,delete_after=5)
            else:
                # escolhe o GIF e monta o embed
                gif = choice(list(gifLinks))
                embed = discord.Embed(title=f'{ interact.user.global_name} Beijou {quem.global_name}', color=0xFF00FF)
                embed.set_image(url=gif)
                await interact.response.send_message(embed=embed,delete_after=10)

        # Embed do Beijo
        embed = discord.Embed(title=f'{interaction.user.global_name} Beijou {quem.global_name}', color=0xFF00FF)
        embed.set_image(url=gif)

        # botao de retribuir
        view = discord.ui.View()
        btn = discord.ui.Button(label='Retribuir', style=discord.ButtonStyle.red)
        view.add_item(btn)
        btn.callback = retribuir

        # envia o embed com o botão
        await interaction.response.send_message(embed=embed, view=view, delete_after=10)

    @app_commands.command(name='gay', description='Veja o quanto um membro é Gay')
    async def gay(self, interaction:discord.Interaction, quem:discord.Member):
        # Verifica o status do BOT
        if not await verificaBot(self.bot, interaction, quem):
            return
        
        #Verificando se marcou o trevor e enviado o embed
        p = randint(0,100)
        if quem.id == int(os.getenv('DONO')):
            p = 0
        embed = discord.Embed(title=f'O {quem.global_name} é {p}% gay segundo meus cálculos! 🏳️‍🌈', color=0xFF00FF)
        embed.add_field(name='',value=f'📌 use /gay para saber o quanto é o nível gay de uma pessoa! BY:KING', inline=False)
        await interaction.response.send_message(embed=embed,delete_after=40)
        return

    @app_commands.command(name='avatar', description='Pega o avatar de um membro')
    @app_commands.describe(quem = 'O Avatar de quem que você quer pegar?')
    async def avatar(self, interaction:discord.Interaction,quem:discord.Member):
        # Verifica o status do BOT
        if not await verificaBot(self.bot, interaction, quem):
            return

        #Cria o embed e envia
        await interaction.response.send_message(f'Aqui está o avatar de {quem.global_name}',delete_after=40)
        embed = discord.Embed(title=f'{quem.global_name}', color=0xFF00FF)
        embed.set_image(url= quem.display_avatar.url)
        await interaction.channel.send(embed=embed,delete_after=40)

    @app_commands.command(name='video-link', description='Baixa um video do youtube e manda aqui')
    @app_commands.describe(link='Cole o Link de um Video do Youtube')
    async def youtube_video(self, interaction: discord.Interaction, link: str):
        # 1. Verificando configurações do servidor
        sv = ServerConfig(self.bot,interaction.guild)
        if interaction.guild.id in sv.servers_off():
            await interaction.response.send_message('To Off', delete_after=20)
            return

        if interaction.user.id in sv.ignore_list():
            await interaction.response.send_message('Você está na minha Ignore List', delete_after=10)
            return

        # 2. DEFER: Essencial para comandos demorados
        await interaction.response.defer(thinking=True)

        # folder = "midia/downloads"
        # if not os.path.exists(folder):
        #     os.makedirs(folder)

        ydl_opts = {
            # Prioriza MP4 (vídeo + áudio juntos) de até 720p e menor que 10MB, com fallback para o melhor MP4/formato disponível
            'format': 'best[ext=mp4][filesize<10M]/bestvideo[ext=mp4][height<=720]+bestaudio[ext=m4a]/best[ext=mp4]/best',
            'merge_output_format': 'mp4',
            'outtmpl': 'downloads/%(id)s.%(ext)s',
            'noplaylist': True,
            'nocheckcertificate': True,
            'quiet': True,
            'no_warnings': True,
            'default_search': 'auto',
            'extractor_args': {
                'youtube': {
                    'player_client': ['android', 'ios', 'web']
                }
            },
        }

        try:
            with YoutubeDL(ydl_opts) as ydl:
                info = ydl.extract_info(link, download=False)

                if info.get('duration', 0) > 360:
                    await interaction.followup.send("❌ Vídeo muito longo (máximo 6 min).")
                    return

                # Download real
                info_final = ydl.extract_info(link, download=True)
                file_path = ydl.prepare_filename(info_final)

            # 3. Enviar o arquivo
            if os.path.exists(file_path):
                with open(file_path, 'rb') as f:
                    # Usamos followup porque já demos o defer no início
                    await interaction.followup.send(content=f"✅ **{info.get('title')}**", file=discord.File(f))

                os.remove(file_path)
                os.removedirs('downloads')
            else:
                await interaction.followup.send("❌ Erro ao localizar o arquivo baixado.")

        except Exception as e:
            print(f"ERRO: {e}")
            await interaction.followup.send(f"💥 Ocorreu um erro ao processar o vídeo.")

async def setup(bot):
    await bot.add_cog(Commands(bot))