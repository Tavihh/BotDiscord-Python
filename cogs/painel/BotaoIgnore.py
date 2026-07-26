import discord

class SelectMembroIgnore(discord.ui.UserSelect):
    def __init__(self, sv):
        super().__init__(
            placeholder="Selecione um membro do servidor...",
            min_values=1,
            max_values=1,
            custom_id="select_membro_ignore"
        )
        self.sv = sv

    async def callback(self, interaction: discord.Interaction):
        # Guarda o usuário selecionado na View para os botões utilizarem
        membro_selecionado = self.values[0]
        self.view.membro_selecionado = membro_selecionado

        is_ignored = membro_selecionado.id in self.sv.ignore_list()
        status_txt = "🔴 Na Ignore List" if is_ignored else "🟢 Fora da Ignore List"

        # Atualiza o Embed avisando qual membro foi selecionado
        embed = interaction.message.embeds[0]
        
        # Atualiza ou adiciona campo com o membro selecionado
        if len(embed.fields) > 2:
            embed.set_field_at(2, name="Membro Selecionado", value=f"{membro_selecionado.mention} ({status_txt})", inline=False)
        else:
            embed.add_field(name="Membro Selecionado", value=f"{membro_selecionado.mention} ({status_txt})", inline=False)

        await interaction.response.edit_message(embed=embed, view=self.view)


class BotaoAddIgnore(discord.ui.Button):
    def __init__(self, sv):
        super().__init__(label="Adicionar", style=discord.ButtonStyle.green, emoji="➕", custom_id="btn_add_ignore")
        self.sv = sv

    async def callback(self, interaction: discord.Interaction):
        membro = getattr(self.view, 'membro_selecionado', None)
        
        if not membro:
            await interaction.response.send_message("❌ Selecione um membro no menu primeiro!", ephemeral=True)
            return

        # Executa a adição na lista (no seu banco/config)
        self.sv.add_ignore(membro) # Ajuste para o método do seu ServerConfig

        # Recarrega a lista e atualiza o Embed
        lista = self.sv.ignore_list()
        embed = interaction.message.embeds[0]
        
        texto_lista = "\n".join([f"<@{u_id}>" for u_id in lista]) if lista else "Nenhum usuário na lista."
        embed.set_field_at(0, name="Total Ignorados", value=f"{len(lista)} usuários", inline=False)
        embed.set_field_at(1, name="Usuários Ignorados", value=texto_lista, inline=False)
        embed.set_field_at(2, name="Membro Selecionado", value=f"{membro.mention} (🔴 Na Ignore List)", inline=False)

        await interaction.response.edit_message(embed=embed, view=self.view)


class BotaoRemoveIgnore(discord.ui.Button):
    def __init__(self, sv):
        super().__init__(label="Remover", style=discord.ButtonStyle.red, emoji="➖", custom_id="btn_remove_ignore")
        self.sv = sv

    async def callback(self, interaction: discord.Interaction):
        membro = getattr(self.view, 'membro_selecionado', None)

        if not membro:
            await interaction.response.send_message("❌ Selecione um membro no menu primeiro!", ephemeral=True)
            return

        # Executa a remoção na lista (no seu banco/config)
        self.sv.remove_ignore(membro) # Ajuste para o método do seu ServerConfig

        # Recarrega a lista e atualiza o Embed
        lista = self.sv.ignore_list()
        embed = interaction.message.embeds[0]

        texto_lista = "\n".join([f"<@{u_id}>" for u_id in lista]) if lista else "Nenhum usuário na lista."
        embed.set_field_at(0, name="Total Ignorados", value=f"{len(lista)} usuários", inline=False)
        embed.set_field_at(1, name="Usuários Ignorados", value=texto_lista, inline=False)
        embed.set_field_at(2, name="Membro Selecionado", value=f"{membro.mention} (🟢 Fora da Ignore List)", inline=False)

        await interaction.response.edit_message(embed=embed, view=self.view)