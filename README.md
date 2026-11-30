[README.md](https://github.com/user-attachments/files/35642982/README.md)
# BotDiscord-Python

Bot multifuncional para Discord desenvolvido em Python, com integração de IA via GroqCloud, download/reprodução de mídia, sistema de convites, banco/economia e painel administrativo.

## Pré-requisitos

* **Python 3.10+** instalado
* **Git** instalado
* **FFmpeg** instalado no sistema (necessário para processamento de áudio e vídeo)
* Uma aplicação criada no [Discord Developer Portal](https://discord.com/developers/applications) com um bot gerado e as **Privileged Gateway Intents** ativadas (`Message Content Intent`, `Server Members Intent` e `Presence Intent`)
* Uma chave de API gratuita da [GroqCloud](https://console.groq.com/)

## Instalação e Execução

1. **Clone o repositório e acesse a pasta do projeto:**
   ```bash
   git clone https://github.com/Tavihh/BotDiscord-Python
   cd BotDiscord-Python
   ```

2. **Crie e ative o ambiente virtual:**
   * **Linux / macOS:**
     ```bash
     python -m venv .venv
     source .venv/bin/activate
     ```
   * **Windows (PowerShell):**
     ```powershell
     python -m venv .venv
     .venv\Scripts\Activate.ps1
     ```

3. **Instale as dependências:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Inicie o bot:**
   ```bash
   python index.py
   ```

## Configuração Inicial

Na primeira execução, caso o arquivo `.env` ainda não exista, o próprio terminal solicitará os dados necessários para configurar o bot automaticamente:

* **Nome do Bot:** Nome de identificação do bot
* **Token do Bot:** Token gerado na aba *Bot* do Discord Developer Portal
* **Groq Key:** Chave de API (`gsk_...`) gerada no console da GroqCloud
* **Personalidade do Bot:** Diretriz de comportamento utilizada pela IA nas interações
* **ID do seu perfil:** Seu ID de usuário no Discord (para permissões administrativas)
* **ID do seu Servidor:** ID do servidor principal onde o bot operará
* **Código de Convite do Servidor:** Código final do link de convite (ex: `abc1234` em `discord.gg/abc1234`)

Após preencher essas informações, o bot salvará tudo automaticamente no arquivo `.env` e iniciará em seguida. Nas próximas execuções, basta ativar o ambiente virtual e rodar `python index.py`.
