import discord
from discord import app_commands
from discord.ext import commands
from time import sleep
import os
from dotenv import load_dotenv

ENV_FILE = ".env"
# Carrega o .env se ele existir no diretório
if os.path.exists(ENV_FILE):
    load_dotenv(ENV_FILE)

TOKEN = os.getenv("BOT_TOKEN")
BOT = os.getenv("BOT")
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
DONO = os.getenv("DONO")
GUILD_DONO = os.getenv("GUILD_DONO")
BOT_PERSONALITY = os.getenv("BOT_PERSONALITY")
LINK_SERVER = os.getenv("LINK_SERVER")

# Se não existir ou se alguma das variáveis estiver vazia/faltando
if not TOKEN or not BOT or not GROQ_API_KEY or not DONO or not GUILD_DONO or not BOT_PERSONALITY or not LINK_SERVER:
    print("⚙️ Configuração inicial: arquivo .env ausente ou incompleto.")
    if not BOT: BOT = input("Bot Name: ").strip().lower()
    if not TOKEN: TOKEN = input("Bot Token: ").strip()
    if not GROQ_API_KEY: GROQ_API_KEY = input("Groq Key: ").strip()
    if not BOT_PERSONALITY: BOT_PERSONALITY = input("Personalidade do BOT: ").strip()
    if not DONO: DONO = input("Seu Discord ID: ").strip()
    if not GUILD_DONO: GUILD_DONO = input("Seu Servidor ID: ").strip()
    if not LINK_SERVER: LINK_SERVER = input("Código de Convite do seu Servidor: ").strip()

    with open(ENV_FILE, "w", encoding="utf-8") as f:
        f.write(f"BOT={BOT}\n")
        f.write(f"BOT_TOKEN={TOKEN}\n")
        f.write(f"GROQ_API_KEY={GROQ_API_KEY}\n")
        f.write(f"BOT_PERSONALITY={BOT_PERSONALITY}\n")
        f.write(f"DONO={DONO}\n")
        f.write(f"GUILD_DONO={GUILD_DONO}\n")
        f.write(f"LINK_SERVER={LINK_SERVER}\n")

    # Garante que as variáveis fiquem disponíveis no os.environ para os Cogs
    os.environ["BOT"] = BOT
    os.environ["BOT_TOKEN"] = TOKEN
    os.environ["GROQ_API_KEY"] = GROQ_API_KEY
    os.environ["BOT_PERSONALITY"] = BOT_PERSONALITY
    os.environ["DONO"] = DONO
    os.environ["GUILD_DONO"] = GUILD_DONO
    os.environ["LINK_SERVER"] = LINK_SERVER
    print("✅ Arquivo .env criado e variáveis carregadas!")

# Cria o Banco de Dados
from Clases.DB import iniciar_banco




class MyBot(commands.Bot):
    def __init__(self):
        intents = discord.Intents.default()
        intents.members = True          # Para o sistema de convites/membros
        intents.message_content = True  # Para ler os comandos e falar com a IA
        intents.voice_states = True     # <--- ADICIONE ESTA LINHA PARA A MÚSICA
        intents.presences = True        # Opcional: Para ver status (online/jogando)
        
        super().__init__(command_prefix="!", intents=intents)

    async def setup_hook(self):
        # Percorre os arquivos na pasta 'cogs'
        for filename in os.listdir('./cogs'):
            if filename.endswith('.py'):
                try:
                    await self.load_extension(f'cogs.{filename[:-3]}')
                    print(f'✅ Sucesso ao carregar: {filename}')
                except Exception as e:
                    print(f'❌ Erro ao carregar {filename}: {e}')
        await self.tree.sync()
        total_comandos = len(self.tree.get_commands())
        iniciar_banco()
        print(f"{total_comandos} Comandos sincronizados para {self.user}")

bot = MyBot()
bot.run(TOKEN)