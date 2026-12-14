import os
import subprocess
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

# --- CONFIGURATION ---
# Certifique-se de que este arquivo está no mesmo diretório do ShellBot.sh
SHELLBOT_SCRIPT = "/app/shellbot.sh"
# ----------------------

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Envia mensagem de boas-vindas e instruções de uso."""
    welcome_message = (
        "🤖 **Bem-vindo ao ShellBot - Gerenciador de Docker Compose!**\n\n"
        "Use os comandos abaixo para gerenciar seus múltiplos projetos de Docker.\n\n"
        "📋 /projetos - listar pastas com projetos\n"
        "☑️ /select  - Seleciona um projeto + N\n"
        "🟢 /up      - Cria e inicia um projeto selecionado.\n"
        "💥 /down    - exclui um projeto selecionado.\n"
        "▶️ /start   - Inicia um projeto selecionado.\n"
        "🔄️ /restart - re-inicia um projeto selecionado.\n"
        "⏸️ /stop    - Para um projeto selecionado..\n"
        "⚙️ /ps      - Listar todos os container em execução.\n"
        "🔘 /psall   - Listar todos os contianer em execução ou não.\n"
        "⏫ /update  - Pull, down, up um projeto selecionado.\n"
        "📜 /logs <N|10> - Exibe logs. Ex: /logs\n"
        "\n"
        "⚠️ **Atenção:** Os comandos são executados em todos os diretórios que contêm 'docker-compose.yml'.\n"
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

    await update.message.reply_text(f"⏳ Executando comando: `{full_command}`. Aguarde...", parse_mode='Markdown')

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
    application.add_handler(CommandHandler("start", start))

    # handlers que aceitam múltiplos argumentos, como /logs --tail 50 api
    # Usamos MessageHandler com regex para capturar o comando e todos os argumentos que o seguem.
    # Captura qualquer mensagem que NÃO comece com /
    # O handler de /logs é especial pois o argumento deve ser concatenado:
    async def handle_logs(update: Update, context: ContextTypes.DEFAULT_TYPE):
        # O texto do comando é o texto integral recebido após o /logs
        message_text = context.args[0] if context.args else ""
        await execute_ShellBot(update, context, f"logs --tail {message_text}")

    application.add_handler(CommandHandler("logs", handle_logs))


    # Handler genérico para todos os outros comandos (setup, list, stop, etc.)
    async def generic_command_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
        # Pega o texto completo enviado (ex: "/setup arg1" ou "setup")
        comando = update.message.text.lstrip("/")
        await execute_ShellBot(update, context, comando)

    # Captura qualquer comando (/setup, /list, /stop, etc.)
    application.add_handler(MessageHandler(filters.COMMAND, generic_command_handler))


    # Inicia o bot
    print("🚀 Bot ShellBot iniciado! Aguardando comandos...")
    application.run_polling()

if __name__ == '__main__':
    # Requer a biblioteca python-telegram-bot: pip install python-telegram-bot
    main()