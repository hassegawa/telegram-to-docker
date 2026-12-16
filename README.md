# 🤖 ShellBot: Docker Container Management Utility (CLI)

**ShellBot** é uma ferramenta de linha de comando (Bash Shell Script) projetada para simplificar o ciclo de vida de aplicações conteinerizadas usando Docker Compose. Ele opera em um ambiente de múltiplos projetos, automatizando a execução de comandos em todas as subpastas que contêm um arquivo `docker-compose.yml`.

## 🚀 Funcionalidades Principais

O ShellBot automatiza e orquestra as seguintes operações essenciais do Docker em todos os projetos encontrados:

*   **`setup` (Criar/Iniciar):** Constrói as imagens necessárias e inicia todos os serviços em segundo plano (`docker compose up -d --build`).
*   **`list` (Listar Contêineres):** Lista os contêineres ativos em todos os projetos (`docker ps`).
*   **`stop` (Parar):** Para todos os serviços sem remover os volumes de dados (`docker compose stop`).
*   **`start` (Iniciar):** Inicia os serviços parados em todos os projetos (`docker compose start`).
*   **`logs` (Ver Logs):** Exibe as últimas X linhas de logs para um serviço ou projeto específico.
*   **`update` (Atualizar):** Força a reconstrução e o reinício dos serviços, garantindo que as alterações de código sejam aplicadas (`docker compose up -d --build`).

## ⚙️ Pré-requisitos

Antes de usar o ShellBot, certifique-se de ter os seguintes softwares instalados e configurados no seu sistema:

1.  **Docker Engine:** O motor Docker deve estar instalado e rodando.
2.  **Docker Compose:** A ferramenta Docker Compose deve estar disponível na variável de ambiente PATH.
3.  **Bash:** O script deve ser executado em um ambiente Bash (ex: Git Bash, WSL).

## 🧭 Estrutura de Projeto

O ShellBot é projetado para ser executado no **diretório pai** que contém várias pastas de projeto. Cada subpasta de projeto deve conter um arquivo `docker-compose.yml` válido.

## 📘 Guia de Uso

### 1. Preparação Inicial

Certifique-se de que seu ambiente de trabalho possui a seguinte estrutura (exemplo):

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

### 2. Execução do Script

Para garantir que o script possa executar comandos no contexto do sistema, você deve dar permissão de execução:

```bash
chmod +x ShellBot.sh
```

Os comandos são executados via `./ShellBot.sh <comando> [OPÇÕES...]` no diretório pai (`.`) que contém as subpastas de projetos.

### 3. Comandos Principais

#### `./ShellBot.sh setup`
> Cria e inicia todos os serviços de todos os projetos. Ideal para subir um ambiente do zero.
> *Ação:* Executa `docker compose up -d --build` em cada subdiretório.

#### `./ShellBot.sh list`
> Lista todos os contêineres em execução em todos os projetos.
> *Ação:* Executa `docker ps` (Global).

#### `./ShellBot.sh stop`
> Para todos os serviços de todos os projetos de forma segura.
> *Ação:* Executa `docker compose stop` em cada subdiretório.

#### `./ShellBot.sh start`
> Inicia os serviços que foram parados previamente em todos os projetos.
> *Ação:* Executa `docker compose start` em cada subdiretório.

#### `./ShellBot.sh logs --tail X [SERVICE]`
> Visualiza os logs dos últimos X registros.
> *Exemplo:* `./ShellBot.sh logs --tail 50 api` (mostra 50 logs do serviço 'api').
> *Nota:* Os argumentos `--tail` e o nome do serviço são passados diretamente ao comando log.

#### `./ShellBot.sh update`
> Atualiza ou reconstrui os serviços de todos os projetos. **Use este comando após alterar o código-fonte.**
> *Ação:* Executa `docker compose up -d --build` (Garante que o build seja refeito).

## 💡 Melhorias e Limpeza

*   **Cleanup:** Para parar e remover volumes (USE COM CAUTELA!), você pode criar um wrapper para executar `docker compose down` em todos os projetos.
*   **Logs Detalhados:** Para saber exatamente o que foi feito, utilize o `set -x` no seu ambiente Bash antes de rodar o script.

# 🤖 ShellBot: Docker Container Management Utility

**ShellBot** é uma ferramenta de linha de comando projetada para simplificar o ciclo de vida de aplicações conteinerizadas usando Docker Compose. Ele fornece comandos padronizados para gerenciar o estado dos serviços em múltiplos projetos, facilitando o desenvolvimento e a execução de ambientes complexos.

## 🚀 Funcionalidades Principais

O ShellBot automatiza as seguintes operações essenciais do Docker, operando automaticamente em todos os diretórios que contenham um arquivo `docker-compose.yml`:

*   **`setup` (Criar/Iniciar):** Constrói as imagens necessárias e inicia todos os serviços em segundo plano (`docker compose up -d --build`).
*   **`list` (Listar Contêineres):** Lista os contêineres ativos em todos os projetos monitorados (`docker ps`).
*   **`stop` (Parar):** Para todos os serviços sem remover os volumes de dados (`docker compose stop`).
*   **`start` (Iniciar):** Inicia os serviços parados em todos os projetos (`docker compose start`).
*   **`logs` (Ver Logs):** Exibe as últimas X linhas de logs para um serviço ou projeto específico.
*   **`update` (Atualizar):** Força a reconstrução e o reinício dos serviços, garantindo que as alterações de código sejam aplicadas (`docker compose up -d --build`).

## ⚙️ Pré-requisitos

Antes de usar o ShellBot, certifique-se de ter os seguintes softwares instalados e configurados no seu sistema:

1.  **Docker Engine:** O motor Docker deve estar instalado e rodando.
2.  **Docker Compose:** A ferramenta Docker Compose deve estar disponível na variável de ambiente PATH.

## 🧭 Estrutura de Projeto

O ShellBot foi desenhado para funcionar em um ambiente de múltiplos projetos. Basta executar o script no diretório pai que contém várias pastas de projeto. Cada pasta de projeto deve conter um arquivo `docker-compose.yml` válido.

## 📘 Guia de Uso

### 1. Preparação Inicial

Certifique-se de que seu ambiente de trabalho possui a seguinte estrutura (exemplo):

```
.
├── projects/
│   ├── projeto-api-auth/
│   │   └── docker-compose.yml
│   ├── projeto-web-client/
│   │   └── docker-compose.yml
│   └── projeto-database/
│       └── docker-compose.yml
└── ShellBot.sh (ou ShellBot.ps1)
```

### 2. Comandos Principais

Os comandos são executados no diretório pai (`.`) que contém as subpastas de projetos.

#### `ShellBot setup`
> Cria e inicia todos os serviços de todos os projetos. Ideal para subir um ambiente do zero.
> *Comando Subjacente:* `docker compose up -d --build` em cada subdiretório.

#### `ShellBot list`
> Lista todos os contêineres em execução em todos os projetos.
> *Comando Subjacente:* `docker ps`.

#### `ShellBot stop`
> Para todos os serviços de todos os projetos de forma segura.
> *Comando Subjacente:* `docker compose stop` em cada subdiretório.

#### `ShellBot start`
> Inicia os serviços que foram parados previamente em todos os projetos.
> *Comando Subjacente:* `docker compose start` em cada subdiretório.

## 📘 Guia de Uso (Atualizado)
## 📘 Guia de Uso (CLI: ShellBot.sh)

Esta seção detalha como utilizar o ShellBot através da linha de comando (Bash).

### 1. Preparação Inicial
... (O restante da seção 1 permanece o mesmo) ...

## 🟢 Guia de Uso (Telegram Bot: bot.py)

Esta seção descreve como usar o gerenciamento de projetos via Telegram.

### 1. Pré-requisitos do Bot
*   **Token:** Você precisa de um token do BotFather.
*   **Biblioteca Python:** Instale a biblioteca `python-telegram-bot` (`pip install python-telegram-bot`).
*   **Execução:** Execute o script `python bot.py` para iniciar o bot.

### 2. Uso no Telegram
Basta iniciar uma conversa com o bot (`/start`). O bot guiará o usuário pelos comandos:
*   `/select`: Para listar projetos e selecionar um alvo.
*   `/up`, `/down`, `/restart`: Para executar operações nos projetos selecionados.

**Lembre-se:** Ambas as plataformas (CLI e Bot) operam sobre o mesmo motor de gestão Docker fornecido pelo `ShellBot.sh`.

**Atenção:** O ShellBot agora suporta dois modos de operação:
1. **GLOBAL:** Executa o comando em todos os projetos (usando `setup`, `stop`, `start`, `update`).
2. **ESPECÍFICO:** Executa o comando em um projeto ou serviço nomeado.

### 1. Preparação Inicial
... (O restante da seção 1 permanece o mesmo) ...

### 2. Comandos Principais e Sintaxe

| Comando | Uso | Descrição |
| :--- | :--- | :--- |
| `./shellbot.sh list` | Sem argumentos | **LISTAGEM:** Exibe uma lista detalhada de **todos os projetos** encontrados e os serviços que cada um possui. |
| `./shellbot.sh setup` | Sem argumentos | **GLOBAL SETUP:** Cria e inicia todos os serviços de **TODOS** os projetos. Ideal para subir o ambiente do zero. |
| `./shellbot.sh stop` | Sem argumentos | **GLOBAL STOP:** Para todos os serviços de **TODOS** os projetos. |
| `./shellbot.sh start` | Sem argumentos | **GLOBAL START:** Inicia os serviços parados em **TODOS** os projetos. |
| `./shellbot.sh update` | Sem argumentos | **GLOBAL UPDATE:** Força a reconstrução e o reinício de **TODOS** os projetos. **Use após alterar o código-fonte.** |
| `./shellbot.sh logs <PROJETO> <SERVICO> [OPÇÕES...]` | Requer 2+ argumentos | **LOGS ESPECÍFICOS:** Exibe os logs de um serviço específico dentro de um projeto específico. |
| `./shellbot.sh stop <PROJETO>` | Requer 1 argumento | **PARAR PROJETO:** Para o projeto inteiro especificado. |
| `./shellbot.sh start <PROJETO>` | Requer 1 argumento | **INICIAR PROJETO:** Inicia um projeto específico. |

### 3. Exemplos de Uso

**Listar Projetos e Serviços:**
```bash
./shellbot.sh list
```
*Resultado:* Mostrará `projeto-api-auth` e seus serviços (`api`, `db`).

**Parar Apenas o Projeto de API:**
```bash
./shellbot.sh stop projeto-api-auth
```

**Ver Logs de um Serviço Específico:**
```bash
./shellbot.sh logs projeto-web-client frontend --tail 50
```

**Atualizar Todos os Projetos (Global):**
```bash
./shellbot.sh update
```
## 📘 Guia de Uso (Atualizado)

**Atenção:** O ShellBot agora suporta dois modos de operação:
1. **GLOBAL:** Executa o comando em todos os projetos (usando `setup`, `stop`, `start`, `update`).
2. **ESPECÍFICO:** Executa o comando em um projeto ou serviço nomeado.

### 1. Preparação Inicial
... (O restante da seção 1 permanece o mesmo) ...

### 2. Comandos Principais e Sintaxe

| Comando | Uso | Descrição |
| :--- | :--- | :--- |
| `./sehllbot.sh list` | Sem argumentos | **LISTAGEM:** Exibe uma lista detalhada de **todos os projetos** encontrados e os serviços que cada um possui. |
| `./sehllbot.sh setup` | Sem argumentos | **GLOBAL SETUP:** Cria e inicia todos os serviços de **TODOS** os projetos. Ideal para subir o ambiente do zero. |
| `./sehllbot.sh stop` | Sem argumentos | **GLOBAL STOP:** Para todos os serviços de **TODOS** os projetos. |
| `./sehllbot.sh start` | Sem argumentos | **GLOBAL START:** Inicia os serviços parados em **TODOS** os projetos. |
| `./sehllbot.sh update` | Sem argumentos | **GLOBAL UPDATE:** Força a reconstrução e o reinício de **TODOS** os projetos. **Use após alterar o código-fonte.** |
| `./sehllbot.sh logs <PROJETO> <SERVICO> [OPÇÕES...]` | Requer 2+ argumentos | **LOGS ESPECÍFICOS:** Exibe os logs de um serviço específico dentro de um projeto específico. |
## 🌐 Integração com Telegram Bot (Interface Interativa)

Além de ser utilizado via linha de comando (`./shellbot.sh`), o gerenciamento dos projetos pode ser realizado de forma mais intuitiva através de um Bot no Telegram, desenvolvido em Python (`bot.py`).

Este bot utiliza o **ShellBot CLI** como seu motor de execução, recebendo os comandos e gerenciando a saída de forma organizada.

**Como Funciona:**
1.  Um usuário interage com o bot no Telegram.
2.  O bot coleta o comando (`/up`, `/down`, `/logs`, etc.) e os argumentos.
3.  Ele encapsula esse comando em um chamado ao `ShellBot.sh` (o motor principal).
4.  O resultado (sucesso, falha, logs) é formatado e retornado ao usuário no chat, fornecendo uma experiência de usuário mais amigável.

**Comandos Principais do Bot:**
*   `/start`: Mensagem de boas-vindas com um guia de comandos interativos.
*   `/select`: Seleciona um projeto pelo ID (necessário para operações específicas).
*   `/up`, `/down`, `/restart`: Executa operações de ciclo de vida nos projetos selecionados.
*   `/logs <N|10>`: Exibe os logs do projeto selecionado.

**Requisito:** Para rodar o bot, é necessário configurar o ambiente Python (`python-telegram-bot`) e executar o arquivo `bot.py`.
| `./sehllbot.sh stop <PROJETO>` | Requer 1 argumento | **PARAR PROJETO:** Para o projeto inteiro especificado. |
| `./sehllbot.sh start <PROJETO>` | Requer 1 argumento | **INICIAR PROJETO:** Inicia um projeto específico. |

### 3. Exemplos de Uso

**Listar Projetos e Serviços:**
```bash
./sehllbot.sh list
```
*Resultado:* Mostrará `projeto-api-auth` e seus serviços (`api`, `db`).

**Parar Apenas o Projeto de API:**
```bash
./sehllbot.sh stop projeto-api-auth
```

**Ver Logs de um Serviço Específico:**
```bash
./sehllbot.sh logs projeto-web-client frontend --tail 50
```

**Atualizar Todos os Projetos (Global):**
```bash
./sehllbot.sh update
```

#### `ShellBot logs --tail X [SERVICE]`
> Visualiza os logs dos últimos X registros.
> *Exemplo:* `ShellBot logs --tail 50 api` (mostra 50 logs do serviço 'api').
> *Comando Subjacente:* `docker compose logs --tail X [SERVICE]` em cada subdiretório.

#### `ShellBot update`
> Atualiza ou reconstrui os serviços de todos os projetos. **Use este comando após alterar o código-fonte.**
> *Comando Subjacente:* `docker compose up -d --build` (Garante que o build seja refeito).

## 💡 Dicas Avançadas

*   **Parar e Limpar:** Para parar *e* remover volumes (use com cautela!), você pode adicionar um comando `ShellBot cleanup` que executa `docker compose down`.
*   **Scripts Customizados:** Se precisar adicionar lógica específica (ex: rodar migrações de banco de dados), crie um wrapper de shell script ao redor do ShellBot para orquestrar os passos.

---
