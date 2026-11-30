import discord

class SelectMembroAdm(discord.ui.UserSelect):
    def __init__(self, sv):
        super().__init__(
            placeholder="Selecione um membro do servidor...",
            min_values=1,
            max_values=1,
            custom_id="select_membro_adm"
        )
        self.sv = sv

    async def callback(self, interaction: discord.Interaction):
        # Guarda o usuário selecionado na View para os botões utilizarem
        membro_selecionado = self.values[0]
        self.view.membro_selecionado = membro_selecionado

        is_ignored = membro_selecionado.id in self.sv.adm_list()
        status_txt = "🔴 Na Adm List" if is_ignored else "🟢 Fora da Adm List"

        # Atualiza o Embed avisando qual membro foi selecionado
        embed = interaction.message.embeds[0]
        
        # Atualiza ou adiciona campo com o membro selecionado
        if len(embed.fields) > 2:
            embed.set_field_at(2, name="Membro Selecionado", value=f"{membro_selecionado.mention} ({status_txt})", inline=False)
        else:
            embed.add_field(name="Membro Selecionado", value=f"{membro_selecionado.mention} ({status_txt})", inline=False)

        await interaction.response.edit_message(embed=embed, view=self.view)


class BotaoAddAdm(discord.ui.Button):
    def __init__(self, sv):
        super().__init__(label="Adicionar", style=discord.ButtonStyle.green, emoji="➕", custom_id="btn_add_adm")
        self.sv = sv

    async def callback(self, interaction: discord.Interaction):
        membro = getattr(self.view, 'membro_selecionado', None)
        
        if not membro:
            await interaction.response.send_message("❌ Selecione um membro no menu primeiro!", ephemeral=True)
            return

        # Executa a adição na lista (no seu banco/config)
        self.sv.add_adm(membro) # Ajuste para o método do seu ServerConfig

        # Recarrega a lista e atualiza o Embed
        lista = self.sv.adm_list()
        embed = interaction.message.embeds[0]
        
        texto_lista = "\n".join([f"<@{u_id}>" for u_id in lista]) if lista else "Nenhum usuário na lista."
        embed.set_field_at(0, name="Total Adms", value=f"{len(lista)} usuários", inline=False)
        embed.set_field_at(1, name="Usuários Adms", value=texto_lista, inline=False)
        embed.set_field_at(2, name="Membro Selecionado", value=f"{membro.mention} (🔴 Na Adm List)", inline=False)

        await interaction.response.edit_message(embed=embed, view=self.view)


class BotaoRemoveAdm(discord.ui.Button):
    def __init__(self, sv):
        super().__init__(label="Remover", style=discord.ButtonStyle.red, emoji="➖", custom_id="btn_remove_adm")
        self.sv = sv

    async def callback(self, interaction: discord.Interaction):
        membro = getattr(self.view, 'membro_selecionado', None)

        if not membro:
            await interaction.response.send_message("❌ Selecione um membro no menu primeiro!", ephemeral=True)
            return

        # Executa a remoção na lista (no seu banco/config)
        self.sv.remove_adm(membro) # Ajuste para o método do seu ServerConfig

        # Recarrega a lista e atualiza o Embed
        lista = self.sv.adm_list()
        embed = interaction.message.embeds[0]

        texto_lista = "\n".join([f"<@{u_id}>" for u_id in lista]) if lista else "Nenhum usuário na lista."
        embed.set_field_at(0, name="Total Adms", value=f"{len(lista)} usuários", inline=False)
        embed.set_field_at(1, name="Usuários Adms", value=texto_lista, inline=False)
        embed.set_field_at(2, name="Membro Selecionado", value=f"{membro.mention} (🟢 Fora da Adm List)", inline=False)

        await interaction.response.edit_message(embed=embed, view=self.view)