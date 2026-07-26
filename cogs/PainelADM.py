import os
import discord
from discord import app_commands
from discord.ext import commands
from dotenv import load_dotenv

# Importa apenas a View (o Select já está embutido nela)
from cogs.painel.PainelAdmView import PainelADMView

load_dotenv()
BOT = os.getenv('BOT')

class PainelADM(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @app_commands.command(name='painel', description='Painel ADM de Gerenciamento')
    @app_commands.checks.has_permissions(administrator=True) # Restringe para administradores
    async def painel(self, interaction: discord.Interaction):
        embed = discord.Embed(
            title="🛠️ Painel de Administração", 
            description="Selecione uma categoria no menu abaixo para configurar o bot.", 
            color=0x00FF00
        )
        embed.set_footer(
            text=f"Solicitado por {interaction.user.display_name}", 
            icon_url=interaction.user.display_avatar.url
        )

        # Instancia a view com o menu e envia só para quem executou
        view = PainelADMView(self.bot, interaction.guild)
        await interaction.response.send_message(embed=embed, view=view, ephemeral=True)

    # Tratamento de erro caso quem use não seja ADM
    @painel.error
    async def painel_error(self, interaction: discord.Interaction, error: app_commands.AppCommandError):
        if isinstance(error, app_commands.MissingPermissions):
            await interaction.response.send_message("❌ Apenas administradores podem usar este painel.", ephemeral=True)
        else:
            # Caso ocorra outro tipo de erro, reabre para o console registrar
            raise error

async def setup(bot):
    await bot.add_cog(PainelADM(bot))