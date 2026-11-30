import discord

class BotaoStatus(discord.ui.Button):
    def __init__(self, sv, status_atual_off: bool):
        # Define rótulo e cor com base no status atual
        label = "Ligar Bot" if status_atual_off else "Desligar Bot"
        style = discord.ButtonStyle.green if status_atual_off else discord.ButtonStyle.red
        emoji = "🟢" if status_atual_off else "🔴"

        super().__init__(label=label, style=style, emoji=emoji, custom_id="btn_toggle_status")
        self.sv = sv

    async def callback(self, interaction: discord.Interaction):
        # Verifica o status no banco/config no exato momento do clique
        is_off = interaction.guild.id in self.sv.servers_off()

        # Alterna o status
        if is_off:
            self.sv.bot_on()
            novo_status = "🟢 Online neste servidor"
            self.label = "Desligar Bot"
            self.style = discord.ButtonStyle.red
            self.emoji = "🔴"
        else:
            self.sv.bot_off()
            novo_status = "🔴 Offline neste servidor"
            self.label = "Ligar Bot"
            self.style = discord.ButtonStyle.green
            self.emoji = "🟢"

        # Atualiza o Embed existente na mensagem
        embed = interaction.message.embeds[0]
        embed.set_field_at(0, name="Status Atual", value=novo_status, inline=False)

        # Edita a mensagem aplicando as mudanças no Embed e na View
        await interaction.response.edit_message(embed=embed, view=self.view)