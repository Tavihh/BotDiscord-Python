import discord
from Clases.ServerConfig import ServerConfig 

async def verificaBot(bot, interaction: discord.Interaction, quem: discord.Member) -> bool:
    sv = ServerConfig(bot, interaction.guild)
    
    # Verificando se o bot está off no servidor
    if interaction.guild.id in sv.servers_off():
        response = (404, 'Estou Off', 20)  # Usando Tupla () em vez de Set {}
        await interaction.response.send_message(response[1], delete_after=response[2])
        return False

    # Verificando se o usuário deve ser ignorado
    if interaction.user.id in sv.ignore_list():
        response = (404, 'Você está na minha Ignore List, não posso te responder aqui', 10)
        await interaction.response.send_message(response[1], delete_after=response[2])
        return False

    # Verificando se o alvo é um bot
    if quem.bot:
        response = (404, 'Isso é um Bot', 10)
        await interaction.response.send_message(response[1], delete_after=response[2])
        return False

    return True  # Passo por todas as verificações com sucesso