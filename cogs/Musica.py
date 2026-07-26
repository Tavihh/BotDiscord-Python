import discord
from discord.ext import commands
from discord import app_commands
import asyncio
import os
from yt_dlp import YoutubeDL
from dotenv import load_dotenv

load_dotenv()

# Configurações do yt-dlp para performance
YDL_OPTIONS = {
    'format': 'bestaudio/best',
    'noplaylist': True,
    'quiet': True,
    'no_warnings': True,
    'default_search': 'ytsearch',
    'source_address': '0.0.0.0'
}

FFMPEG_OPTIONS = {
    'before_options': '-reconnect 1 -reconnect_streamed 1 -reconnect_delay_max 5',
    'options': '-vn',
}

class Musica(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
        self.queue = {} 
        self.bn = os.getenv('BOT', 'Bot') # Fallback para 'Bot' caso o .env falhe

    def get_queue(self, guild_id):
        if guild_id not in self.queue:
            self.queue[guild_id] = []
        return self.queue[guild_id]

    # --- 41. ENTRAR ---
    @app_commands.command(name='entrar', description='Faz o bot entrar na sua call')
    async def entrar(self, interaction: discord.Interaction):
        if interaction.user.voice:
            canal = interaction.user.voice.channel
            if interaction.guild.voice_client:
                await interaction.guild.voice_client.move_to(canal)
            else:
                await canal.connect()
            await interaction.response.send_message(f"Opa, o **{self.bn}** chegou no canal **{canal.name}**! 🎷")
        else:
            await interaction.response.send_message("Entra numa call primeiro!", ephemeral=True)

    # --- 42. SAIR ---
    @app_commands.command(name='sair', description='Expulsa o bot da call')
    async def sair(self, interaction: discord.Interaction):
        if interaction.guild.voice_client:
            await interaction.guild.voice_client.disconnect()
            await interaction.response.send_message(f"Partiu! Se precisar, chama que o **{self.bn}** tá animado! 👋")
        else:
            await interaction.response.send_message("Nem tô em call, tá maluco?", ephemeral=True)

    # --- PLAY ---
    @app_commands.command(name='play', description='Toca uma música do YouTube')
    async def play(self, interaction: discord.Interaction, busca: str):
        await interaction.response.defer()
        
        if not interaction.user.voice:
            return await interaction.followup.send("Entra numa call aí!")

        if not interaction.guild.voice_client:
            await interaction.user.voice.channel.connect()

        with YoutubeDL(YDL_OPTIONS) as ydl:
            try:
                info = ydl.extract_info(f"ytsearch:{busca}", download=False)['entries'][0]
                url = info['url']
                titulo = info['title']
            except:
                return await interaction.followup.send("Achei nada não, patrão.")

        vc = interaction.guild.voice_client
        if not vc.is_playing():
            vc.play(discord.FFmpegPCMAudio(url, **FFMPEG_OPTIONS))
            await interaction.followup.send(f"🎶 Soltando o som: **{titulo}**")
        else:
            self.get_queue(interaction.guild_id).append((url, titulo))
            await interaction.followup.send(f"✅ Na fila: **{titulo}**")

    # --- 43. EFEITO ---
    @app_commands.command(name='efeito', description='Toca um som de efeito rápido')
    async def efeito(self, interaction: discord.Interaction, nome: str):
        await interaction.response.send_message(f"O **{self.bn}** tá preparando a corneta... (Configure os arquivos locais primeiro!)")

    # --- 44. NARRAR ---
    @app_commands.command(name='narrar', description='O bot fala o que você escreveu na call')
    async def narrar(self, interaction: discord.Interaction, texto: str):
        await interaction.response.send_message(f"Vou mandar o papo na call: '{texto}'")

    # --- 45. VOLUME ---
    @app_commands.command(name='volume', description='Ajusta a altura do som (0-100)')
    async def volume(self, interaction: discord.Interaction, nivel: int):
        if interaction.guild.voice_client and interaction.guild.voice_client.source:
            if not isinstance(interaction.guild.voice_client.source, discord.PCMVolumeTransformer):
                interaction.guild.voice_client.source = discord.PCMVolumeTransformer(interaction.guild.voice_client.source)
            
            interaction.guild.voice_client.source.volume = nivel / 100
            await interaction.response.send_message(f"🔊 Volume ajustado pra **{nivel}%**.")
        else:
            await interaction.response.send_message("Tô mudo agora, não tem nada tocando.")

    # --- 46. PLAYLIST ---
    @app_commands.command(name='playlist', description='Mostra a fila de músicas atual')
    async def playlist(self, interaction: discord.Interaction):
        fila = self.get_queue(interaction.guild_id)
        if not fila:
            return await interaction.response.send_message("Fila vazia. O silêncio é ensurdecedor.")
        
        lista = "\n".join([f"{i+1}. {t[1]}" for i, t in enumerate(fila[:10])])
        await interaction.response.send_message(f"🗒️ **Próximas do Zeca:**\n{lista}")

    # --- 47. RADIO ---
    @app_commands.command(name='radio', description='Toca uma rádio gamer 24h')
    async def radio(self, interaction: discord.Interaction):
        url_radio = "https://stream.zeno.fm/0r0xa792kwzuv" 
        if not interaction.guild.voice_client:
            if interaction.user.voice:
                await interaction.user.voice.channel.connect()
            else:
                return await interaction.response.send_message("Entra numa call!")
        
        vc = interaction.guild.voice_client
        if vc.is_playing(): vc.stop()
        vc.play(discord.FFmpegPCMAudio(url_radio))
        await interaction.response.send_message(f"📻 Sintonizado na Rádio **{self.bn}**! Só as brabas.")

    # --- 50. MUDO ---
    @app_commands.command(name='stop', description='Para a música na call')
    async def stop(self, interaction: discord.Interaction):
        if interaction.guild.voice_client:
            interaction.guild.voice_client.stop()
            await interaction.response.send_message("🤐 Calando o bico agora!")
        else:
            await interaction.response.send_message("Nem tô tocando nada.")

async def setup(bot):
    await bot.add_cog(Musica(bot))