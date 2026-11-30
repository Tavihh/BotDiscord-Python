import discord
from discord.ext import commands
from discord import app_commands
import os
from Clases.InviteConfig import InviteConfig

class Invite(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
        self.cargo_membro_id = int(os.getenv("CARGO_MEMBRO_ID", 0))
        self.meta_convites = 5

    @app_commands.command(name='postar-registro', description='Posta a mensagem de registro de convites (Dono apenas)')
    @app_commands.checks.has_permissions(administrator=True)
    async def postar_registro(self, interaction: discord.Interaction):
        dono_id = int(os.getenv('DONO', 0))
        if interaction.user.id != dono_id:
            await interaction.response.send_message("❌ **Acesso Negado.**", ephemeral=True)
            return

        embed = discord.Embed(
            title="🎫 Sistema de Convites",
            description=(
                f"Clique no botão abaixo para pegar seu **Link de Convite Único**.\n\n"
                f"Ao trazer **{self.meta_convites} amigos** para o servidor, "
                f"você ganhará automaticamente o cargo <@&{self.cargo_membro_id}>!"
            ),
            color=discord.Color.blue()
        )
        
        view = RegistroView()
        await interaction.channel.send(embed=embed, view=view)
        await interaction.response.send_message("✅ Painel enviado com sucesso!", ephemeral=True)

    @commands.Cog.listener()
    async def on_member_join(self, member):
        if member.bot: return
        if member.guild.id == int(os.getenv('GUILD_DONO', 0)): return
        
        inv_db = InviteConfig(self.bot, member.guild)
        try:
            # Busca a lista em tempo real direto da API do Discord
            invites_atuais = await member.guild.invites()
            
            for inv_disc in invites_atuais:
                dados = inv_db.buscar_dono_do_convite(inv_disc.code)
                
                # Se o convite existe na tabela E houve uma nova utilização registrada pelo Discord
                if dados and inv_disc.uses > dados['usos_atuais']:
                    # CORREÇÃO: Passando o código E os usos reais da API do Discord para sincronizar o banco
                    res = inv_db.adicionar_uso(inv_disc.code, inv_disc.uses)
                    if not res: continue
                    
                    user_id_dono = int(res['user_id'])
                    
                    # Defesa robusta: Garante que usamos o maior valor em tempo real
                    total_usos = res['usos_atuais'] if res['usos_atuais'] >= inv_disc.uses else inv_disc.uses
                    
                    dono = member.guild.get_member(user_id_dono)
                    
                    # Cálculo exato de quantos faltam
                    faltam = self.meta_convites - total_usos

                    # 1. Feedback imediato na DM do dono do link
                    if dono:
                        try:
                            progresso = f"{total_usos:02d}/{self.meta_convites:02d}"
                            
                            if total_usos < self.meta_convites:
                                await dono.send(
                                    f"✅ **+1 Recruta!** {member.name} entrou pelo seu link.\n"
                                    f"📊 Progresso: **{progresso}** — Faltam apenas **{max(0, faltam)}** para você ganhar o cargo! 🫡"
                                )
                            else:
                                await dono.send(f"✅ **+1 Recruta!** {member.name} entrou pelo seu link.")
                        except: 
                            pass

                    # 2. Executa a rotina de premiação caso a meta tenha sido atingida
                    if total_usos >= self.meta_convites and res['meta_batida'] == 0:
                        cargo = member.guild.get_role(self.cargo_membro_id)
                        
                        if cargo and dono:
                            try:
                                await dono.add_roles(cargo)
                                inv_db.set_meta_batida(user_id_dono)
                                
                                await dono.send(f"🎖️ **MISSÃO CUMPRIDA!** Você atingiu a meta e agora é um **{cargo.name}**!")

                                canal_id = os.getenv('CANAL_BOAS_VINDAS')
                                canal_boas_vindas = member.guild.get_channel(int(canal_id)) if canal_id else member.guild.system_channel
                                
                                if canal_boas_vindas:
                                    await canal_boas_vindas.send(
                                        f"🎊 **NOVO MEMBRO OFICIAL!** 🎊\n"
                                        f"Parabéns {dono.mention}! Você recrutou **{total_usos}** combatentes e agora possui o cargo **{cargo.name}**! 🫡"
                                    )
                            except Exception as e:
                                print(f"Erro ao premiar membro: {e}")
                    
                    break # Interrompe o laço após localizar o convite utilizado
        except Exception as e:
            print(f"Erro ao rastrear convite: {e}")

class RegistroView(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None)

    @discord.ui.button(label="Gerar meu Link", style=discord.ButtonStyle.green, custom_id="gerar_invite")
    async def generar_btn(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.defer(ephemeral=True) 

        bot = interaction.client
        inv_db = InviteConfig(bot, interaction.guild)
        codigo_salvo = inv_db.buscar_convite(interaction.user.id)

        if codigo_salvo:
            link = f"https://discord.gg/{codigo_salvo}"
            await interaction.followup.send(f"Você já tem um link ativo: {link}", ephemeral=True)
            return

        canal = interaction.guild.system_channel or interaction.channel
        try:
            invite = await canal.create_invite(max_age=0, max_uses=0, unique=True, reason=f"Convite de {interaction.user.name}")
            inv_db.registrar_convite(interaction.user.id, invite.code)
            
            try:
                await interaction.user.send(f"🚀 **Seu link exclusivo:** {invite.url}")
                await interaction.followup.send("Mandei o link na sua DM! 📩", ephemeral=True)
            except:
                await interaction.followup.send(f"Sua DM está fechada, então aqui está seu link: {invite.url}", ephemeral=True)
        except Exception as e:
            await interaction.followup.send("Erro ao criar link. Verifique minhas permissões.", ephemeral=True)

async def setup(bot):
    cog = Invite(bot)
    await bot.add_cog(cog)
    bot.add_view(RegistroView())
    print("✅ Sistema de Convites: View Persistente Registrada.")