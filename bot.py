import os
import subprocess
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

# --- CONFIGURATION ---
# Certifique-se de que este arquivo está no mesmo diretório do ShellBot.sh
SHELLBOT_SCRIPT = "/app/shellbot.sh"
# ----------------------

ids_raw = os.getenv("AUTHORIZED_USERS", "")
UNSAFE_MODE = os.getenv("UNSAFE_MODE", "false").strip().lower() in ("true", "1", "yes")

AUTHORIZED_USERS = [
    int(uid.strip()) for uid in ids_raw.split(",") if uid.strip().isdigit()
]

# Logs de validação de segurança
if UNSAFE_MODE:
    print("ATTENTION: UNSAFE_MODE ACTIVATED! Any user can execute commands on this bot.")
elif not AUTHORIZED_USERS:
    print("ALERT: The AUTHORIZED_USERS list is empty and INSECURE_MODE is disabled! No user will be able to execute commands on this bot.")
else:
    print(f"Safe mode active with {len(AUTHORIZED_USERS)} authorized user(s).")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Envia mensagem de boas-vindas e instruções de uso."""
    welcome_message = (
        "🤖 **Welcome to ShellBot - Docker Compose Manager!**\n\n"
        "Use the commands below to manage your multiple Docker projects.\n\n"
        "📋 /projetos - list folders with projects\n"
        "☑️ /select  - Select a project + N\n"
        "🟢 /up      - Create and start a selected project.\n"
        "💥 /down    - remove a selected project.\n"
        "▶️ /start   - Start a selected project.\n"
        "🔄️ /restart - restart a selected project.\n"
        "⏸️ /stop    - Stop a selected project.\n"
        "⚙️ /ps      - List all running containers.\n"
        "🔘 /psall   - List all containers, running or not.\n"
        "⏫ /update  - Pull, down, up a selected project.\n"
        "📜 /logs <N|10> - Display logs. Ex: /logs\n"
        "\n"
        "⚠️ Attention: Commands are run in all directories containing 'docker-compose.yml'.\n"
    )
    await update.message.reply_text(welcome_message, parse_mode='Markdown')

async def execute_ShellBot(update: Update, context: ContextTypes.DEFAULT_TYPE, command: str) -> None:
    """
    Executa o comando passado (ex: setup, stop, logs --tail 50 api)
    usando o ShellBot.sh.
    """
    
    # Monta o comando completo para execução no Bash
    # O comando pode receber múltiplos argumentos, por isso usamos o comando completo.
    full_command = f"{SHELLBOT_SCRIPT} {command}"

    await update.message.reply_text(f"⏳ Executando comando: `{command}`. Aguarde...", parse_mode='Markdown')

    try:
        # Executa o comando no subprocess.capture_output=True para obter stdout/stderr
        process = subprocess.run(
            full_command, 
            shell=True, 
            check=True, 
            capture_output=True, 
            text=True,
            cwd=os.getcwd() # Executa no diretório atual, onde o ShellBot.sh está
        )
        
        # Envia o resultado completo retornado pelo shell script
        result = process.stdout
        if result:
            await update.message.reply_text(
                f"✅ **Resultado da Execução:**\n```bash\n{result.strip()}\n```",
                parse_mode='Markdown'
            )
        else:
            await update.message.reply_text("✅ Comando executado com sucesso, mas nenhum output foi retornado.")

    except subprocess.CalledProcessError as e:
        error_output = f"❌ **ERRO DE EXECUÇÃO:**\n\nComando falhou com código de saída {e.returncode}.\n\n**Erro (Stderr):**\n```\n{e.stderr.strip()}\n```"
        await update.message.reply_text(error_output, parse_mode='Markdown')
    except FileNotFoundError:
        await update.message.reply_text(
            f"❌ **ERRO FATAL:** O script `{SHELLBOT_SCRIPT}` não foi encontrado. Verifique se o script existe e se as permissões de execução estão corretas (`chmod +x ShellBot.sh`).",
            parse_mode='Markdown'
        )
    except Exception as e:
        await update.message.reply_text(f"❌ **ERRO INESPERADO:** {e}", parse_mode='Markdown')

def main():
    """Função principal para inicializar o bot."""
    # ⚠️ OBSERVAÇÃO: Substitua 'SEU_TOKEN_AQUI' pelo token real do seu bot do BotFather
    TOKEN = os.environ.get('TELEGRAM_TOKEN')

    # Cria a aplicação e passa o token
    application = Application.builder().token(TOKEN).build()

    # --- Command Handlers ---
    # /start
    application.add_handler(CommandHandler("help", start))

    # handlers que aceitam múltiplos argumentos, como /logs --tail 50 api
    # Usamos MessageHandler com regex para capturar o comando e todos os argumentos que o seguem.
    # Captura qualquer mensagem que NÃO comece com /
    # O handler de /logs é especial pois o argumento deve ser concatenado:
    # async def handle_logs(update: Update, context: ContextTypes.DEFAULT_TYPE):
    #     # O texto do comando é o texto integral recebido após o /logs
    #     message_text = context.args[0] if context.args else ""
    #     await execute_ShellBot(update, context, f"logs {message_text}")

    # application.add_handler(CommandHandler("logs", handle_logs))


    # Handler genérico para todos os outros comandos (setup, list, stop, etc.)
    async def generic_command_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
        # Pega o texto completo enviado (ex: "/setup arg1" ou "setup")
        comando = update.message.text.lstrip("/")
        await execute_ShellBot(update, context, comando)

    # Captura qualquer comando (/setup, /list, /stop, etc.)
    if UNSAFE_MODE:
        filtro_comando = filters.COMMAND
    else:
        filtro_comando = filters.COMMAND & filters.User(user_id=AUTHORIZED_USERS)

    application.add_handler(MessageHandler(filtro_comando, generic_command_handler))

    # Inicia o bot
    print("🚀 Bot ShellBot iniciado! Aguardando comandos...")
    application.run_polling()

if __name__ == '__main__':
    # Requer a biblioteca python-telegram-bot: pip install python-telegram-bot
    main()