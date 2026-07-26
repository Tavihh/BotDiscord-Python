import discord
from Clases.ServerConfig import ServerConfig
from cogs.painel.BotaoStatus import BotaoStatus
from cogs.painel.BotaoIgnore import BotaoAddIgnore 
from cogs.painel.BotaoIgnore import BotaoRemoveIgnore 
from cogs.painel.BotaoIgnore import SelectMembroIgnore 
from cogs.painel.BotaoAdm import BotaoAddAdm 
from cogs.painel.BotaoAdm import BotaoRemoveAdm 
from cogs.painel.BotaoAdm import SelectMembroAdm 


class PainelSelect(discord.ui.Select):
    def __init__(self, bot, guild):
        self.bot = bot
        self.sv = ServerConfig(bot, guild)  # Inicializa com None, será atualizado no callback
        options = [
            discord.SelectOption(
                label="Status do Bot", 
                description="Ligar/Desligar comandos neste servidor", 
                emoji="🟢"
            ),
            discord.SelectOption(
                label="Lista de Ignorados", 
                description="Gerenciar usuários na Ignore List", 
                emoji="🚫"
            ),
            discord.SelectOption(
                label="Lista de Adms", 
                description="Gerenciar usuários na Admin List", 
                emoji="🛡️"
            ),
            discord.SelectOption(
                label="Informações do Servidor", 
                description="Ver estatísticas da guilda", 
                emoji="📊"
            ),
        ]
        super().__init__(placeholder="Selecione uma opção de gerenciamento...", options=options)

    async def callback(self, interaction: discord.Interaction):
        # Aqui você altera o Embed dependendo do que o ADM escolheu
        opcao = self.values[0]

        for child in self.view.children.copy():
            if isinstance(child, discord.ui.Button) and child.custom_id == "btn_toggle_status":
                self.view.remove_item(child)

        # 2. Lógica para Status do Bot
        if opcao == "Status do Bot":
            is_off = interaction.guild.id in self.sv.servers_off()
            status_texto = "🔴 Offline neste servidor" if is_off else "🟢 Online neste servidor"

            embed = discord.Embed(
                title="⚙️ Gerenciamento: Status do Bot",
                description="Aqui você pode alternar o status do bot para este servidor.",
                color=0x3498db
            )
            embed.add_field(name="Status Atual", value=status_texto, inline=False)

            # Instancia e adiciona o botão dinâmico na View
            botao = BotaoStatus(self.sv, status_atual_off=is_off)
            self.view.add_item(botao)

            await interaction.response.edit_message(embed=embed, view=self.view)

        elif opcao == "Lista de Ignorados":
            # 1. Limpa componentes antigos da view
            for child in self.view.children.copy():
                if child.custom_id in ["select_membro_ignore", "btn_add_ignore", "btn_remove_ignore", "btn_toggle_status"]:
                    self.view.remove_item(child)

            # 2. Puxa dados atualizados
            lista = self.sv.ignore_list()
            texto_lista = "\n".join([f"<@{user_id}>" for user_id in lista]) if lista else "Nenhum usuário ignorado."

            embed = discord.Embed(
                title="🚫 Gerenciamento: Ignore List",
                description="Usuários na Ignore List não conseguem usar comandos do bot.",
                color=0xe74c3c
            )
            embed.add_field(name="Total Ignorados", value=f"{len(lista)} usuários", inline=False)
            embed.add_field(name="Usuários Ignorados", value=texto_lista, inline=False)

            # 3. Adiciona o UserSelect e os botões à View
            self.view.add_item(SelectMembroIgnore(self.sv))
            self.view.add_item(BotaoAddIgnore(self.sv))
            self.view.add_item(BotaoRemoveIgnore(self.sv))

            await interaction.response.edit_message(embed=embed, view=self.view)

        elif opcao == "Lista de Adms":
            # 1. Limpa componentes antigos da view
            for child in self.view.children.copy():
                if child.custom_id in ["select_membro_adm", "btn_add_adm", "btn_remove_adm", "btn_toggle_status"]:
                    self.view.remove_item(child)

            # 2. Puxa dados atualizados
            lista = self.sv.adm_list()
            texto_lista = "\n".join([f"<@{user_id}>" for user_id in lista]) if lista else "Nenhum usuário na lista."

            embed = discord.Embed(
                title="🛡️ Gerenciamento: Admin List",
                description="Usuários na Admin List têm acesso total ao bot.",
                color=0x2ecc71
            )
            embed.add_field(name="Total Adms", value=f"{len(lista)} usuários", inline=False)
            embed.add_field(name="Usuários Adms", value=texto_lista, inline=False)

            # 3. Adiciona o UserSelect e os botões à View
            self.view.add_item(SelectMembroAdm(self.sv))
            self.view.add_item(BotaoAddAdm(self.sv))
            self.view.add_item(BotaoRemoveAdm(self.sv))

            await interaction.response.edit_message(embed=embed, view=self.view)

        elif opcao == "Informações do Servidor":
            embed = discord.Embed(
                title="📊 Informações do Servidor",
                description=f"Estatísticas de **{interaction.guild.name}**",
                color=0xf1c40f
            )
            embed.add_field(name="Membros", value=str(interaction.guild.member_count), inline=True)
            embed.add_field(name="ID do Servidor", value=str(interaction.guild.id), inline=True)
            
            await interaction.response.edit_message(embed=embed, view=self.view)