# 🐳 Telegram-to-Docker Setup Guide

This guide provides step-by-step instructions for setting up and running the Telegram-to-Docker orchestration bot.

## 🚀 Prerequisites

Before starting, ensure you have:
1.  Docker installed and running.
2.  Docker Compose (or the modern `docker compose` command) installed.
3.  BotFather credentials for a Telegram Bot Token.

Ensure that your working environment has the following structure (example):

```
.
├── ~/services/
│   ├── projeto-api-auth/
│   │   └── docker-compose.yml
│   ├── projeto-web-client/
│   │   └── docker-compose.yml
│   └── projeto-database/
│       └── docker-compose.yml

```

## ⚙️ Setup Steps

### 1. Create a Telegram Bot
*   Follow this guide to create your bot and obtain its token: [Create a Telegram Bot via BotFather](https://canaltech.com.br/apps/como-criar-um-bot-no-telegram-botfather/).

### 2. Initialize Project Directories
Create a main directory for your bot orchestration and necessary data:
```bash
# Create the base directory for the project
mkdir -p ~/services/docker/data

# Navigate into the directory
cd ~/services/docker
````

### 3. Configure Environment Variables

Create a `.env` file in the current directory and populate it with your necessary variables. __Never commit this file to version control.__

```bash
# nano .env or vi .env
```

__`.env` Example:__

```env

PATH_BASE=/app/server
TELEGRAM_TOKEN=YOUR_TELEGRAM_BOT_TOKEN
UNSAFE_MODE=false  
AUTHORIZED_USERS=123456789,987654321

```

- `PATH_BASE`: The base path where your application services are located (e.g., `/app/services`).
- `TELEGRAM_TOKEN`: The unique token provided by BotFather.
- `UNSAFE_MODE`: false , If true AUTHORIZED_USERS not required
- `AUTHORIZED_USERS`: List of authorized users, "data-peer-id"

### 4. Define Docker Compose

Create a `docker-compose.yml` file in the current directory. This file defines the `shellbot_orchestrator` service.

```bash
# nano docker-compose.yml or vi docker-compose.yml
```

__`docker-compose.yml` Example:__

```yaml
services:
  shellbot_orchestrator:
    image: hassegawa/telegram-to-docker:main
    env_file:
      - .env
    volumes:
      # Mounts the local service directory so the container can access other services
      - /home/USER/services:/app/services
      # Mounts data directory for persistent storage
      - ./data:/app/data
      # CRITICAL: Mounts the host's Docker socket. This allows the container 
      # to run `docker` or `docker compose` commands against the host's Docker daemon.
      - /var/run/docker.sock:/var/run/docker.sock
    # Sets high privileges, which is necessary for the container to manage
    # other containers and interact with the Docker daemon.
    privileged: true
```

*__Note on Paths:__* *Ensure you replace `/home/USER/services` with the actual absolute path to the directory containing all your service `docker-compose.yml` files.*

### 5. Run the Orchestrator

Start the bot services in detached mode:

```bash
docker compose up -d
```

## /help to show help

---

# 🇧🇷 Guia de Configuração Telegram-to-Docker

Este guia fornece instruções passo a passo para configurar e rodar o bot orquestrador Telegram-to-Docker.

## 🚀 Pré-requisitos

Antes de começar, certifique-se de ter:

1. Docker instalado e rodando.
2. Docker Compose (ou o comando moderno `docker compose`) instalado.
3. Credenciais do BotFather para obter um Token de Bot Telegram.

Certifique-se de que seu ambiente de trabalho possui a seguinte estrutura (exemplo):

```
.
├── ~/services/
│   ├── projeto-api-auth/
│   │   └── docker-compose.yml
│   ├── projeto-web-client/
│   │   └── docker-compose.yml
│   └── projeto-database/
│       └── docker-compose.yml

```

## ⚙️ Passos de Configuração

### 1. Criar um Bot Telegram

- Siga este guia para criar seu bot e obter seu token: [Criar um Bot Telegram via BotFather](https://canaltech.com.br/apps/como-criar-um-bot-no-telegram-botfather/).

### 2. Inicializar Diretórios do Projeto

Crie um diretório principal para a orquestração do bot e os dados necessários:

```bash
# Criar o diretório base do projeto
mkdir -p ~/services/docker/data

# Navegar para o diretório
cd ~/services/docker
```

### 3. Configurar Variáveis de Ambiente

Crie um arquivo `.env` no diretório atual e preencha-o com as suas variáveis necessárias. __Nunca faça commit deste arquivo no controle de versão.__

```bash
# nano .env ou vi .env
```

__Exemplo de `.env`:__

```env
PATH_BASE=/app/server
TELEGRAM_TOKEN=SEU_TOKEN_DO_BOT_TELEGRAM
UNSAFE_MODE=false  
AUTHORIZED_USERS=123456789,987654321
```

- `PATH_BASE`: O caminho base onde seus serviços de aplicação estão localizados (ex: `/app/services`).
- `TELEGRAM_TOKEN`: O token único fornecido pelo BotFather.
- `UNSAFE_MODE`: false , Se true AUTHORIZED_USERS não é necessário
- `AUTHORIZED_USERS`: Lista de usuário permitidos, "data-peer-id"

### 4. Definir o Docker Compose

Crie um arquivo `docker-compose.yml` no diretório atual. Este arquivo define o serviço `shellbot_orchestrator`.

```bash
# nano docker-compose.yml ou vi docker-compose.yml
```

__Exemplo de `docker-compose.yml`:__

```yaml
services:
  shellbot_orchestrator:
    image: hassegawa/telegram-to-docker:main
    env_file:
      - .env
    volumes:
      # Monta o diretório local dos serviços para que o container possa acessar outros serviços
      - /home/USER/services:/app/services
      # Monta o diretório de dados para armazenamento persistente
      - ./data:/app/data
      # CRÍTICO: Monta o socket Docker do host. Isso permite que o container
      # execute comandos `docker` ou `docker compose` contra o daemon Docker do host.
      - /var/run/docker.sock:/var/run/docker.sock
    # Define privilégios elevados, que são necessários para o container gerenciar
    # outros containers e interagir com o daemon Docker.
    privileged: true
```

*__Nota sobre Caminhos:__* *Certifique-se de substituir `/home/USER/services` pelo caminho absoluto real do diretório que contém todos os arquivos `docker-compose.yml` dos seus serviços.*

### 5. Rodar o Orquestrador

Inicie os serviços do bot em modo desanexado (background):

```bash
docker compose up -d
```

## /help para ajuda