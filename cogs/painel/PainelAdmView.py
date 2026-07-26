import discord
from discord import app_commands
from discord.ext import commands
from cogs.painel.PainelSelect import PainelSelect

# 2. View que junta o Select e Botões de Controle
class PainelADMView(discord.ui.View):
    def __init__(self, bot, guild):
        super().__init__(timeout=60.0) # Fecha a interatividade em 60s
        self.add_item(PainelSelect(bot, guild))

    @discord.ui.button(label="Encerrar", style=discord.ButtonStyle.red, emoji="✖️")
    async def fechar(self, interaction: discord.Interaction, button: discord.ui.Button):
        # Desativa todos os itens ao fechar
        for item in self.children:
            item.disabled = True
        
        embed = discord.Embed(title="Painel ADM Encerrado", color=0x2b2d31)
        await interaction.response.edit_message(embed=embed, view=self)