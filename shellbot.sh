#!/bin/bash


# ===============================================================================
# ShellBot: Docker Compose Management Utility
# Author: Cline AI
# Description: Wrapper script to manage the lifecycle of multiple Docker
# containers defined in different subdirectories, all containing
# a 'docker-compose.yml' file.
# ===============================================================================

# --- CONFIGURATION ---
# Define the file name that signifies a project directory
COMPOSE_FILE="docker-compose.yml"
# ---------------------

# Array to store all project directories found
declare -a PROJECTS=()

# --- UTILITY FUNCTIONS ---

# Function to find all project directories
find_projects() {
# Usa o argumento passado OU a variável de ambiente PATH_BASE
    local path_base="${1:-$PATH_BASE}"
    local arquivo_json="./data/./data/projeto.json"
    local id=1
    local primeiro=true

    # Valida se PATH_BASE foi definida e não está vazia
    if [[ -z "$path_base" ]]; then
        echo "Erro: A variável de ambiente PATH_BASE não está definida." >&2
        return 1
    fi

    # Verifica se o diretório realmente existe
    if [[ ! -d "$path_base" ]]; then
        echo "Erro: Diretório '$path_base' não encontrado." >&2
        return 1
    fi

    echo "[" > "$arquivo_json"

    for dir in "$path_base"/*/; do
        [[ -d "$dir" ]] || continue

        if [[ -f "${dir}docker-compose.yml" ]]; then
            local nome_pasta
            nome_pasta=$(basename "$dir")

            if [[ "$primeiro" == true ]]; then
                primeiro=false
            else
                echo "," >> "$arquivo_json"
            fi

            printf '  {"id": %d, "projeto": "%s"}' "$id" "$nome_pasta" >> "$arquivo_json"
            echo "$id, $nome_pasta"

            ((id++))
        fi
    done

    echo -e "\n]" >> "$arquivo_json"
}

gerenciar_projeto_compose() {
    local acao="$1"
    local linhas="${2:-10}"
    local arquivo_json="./data/./data/projeto.json"

    # 1. Validações
    if [[ -z "$PATH_BASE" ]]; then
        echo "Erro: A variável de ambiente PATH_BASE não está definida." >&2
        return 1
    fi

    if [[ ! -f "$arquivo_json" ]]; then
        echo "Erro: Arquivo '$arquivo_json' não encontrado." >&2
        return 1
    fi

    if [[ -z "$acao" ]]; then
        echo "Erro: Parâmetros insuficientes. Uso: gerenciar_projeto_compose <acao> [linhas]" >&2
        return 1
    fi

    # 2. Busca o projeto pelo ID no ./data/projeto.json
    local nome_projeto
    nome_projeto=$(cat ./data/projetoatual.txt)

    if [[ -z "$nome_projeto" ]]; then
        echo "Erro: Projeto não selecionado" >&2
        return 1
    fi

    local dir_projeto="${PATH_BASE%/}/${nome_projeto}"

    echo $dir_projeto

    if [[ ! -d "$dir_projeto" ]]; then
        echo "Erro: Diretório '$dir_projeto' não existe." >&2
        return 1
    fi

    # 3. Executa o comando e retorna o status de saída do Docker
    case "$acao" in
        up)
            docker compose -f "${dir_projeto}/docker-compose.yml" up -d
            ;;
        start)
            docker compose -f "${dir_projeto}/docker-compose.yml" start
            ;;
        stop)
            docker compose -f "${dir_projeto}/docker-compose.yml" stop
            ;;        
        down)
            docker compose -f "${dir_projeto}/docker-compose.yml" down
            ;;
        restart)
            docker compose -f "${dir_projeto}/docker-compose.yml" restart
            ;;
        pull)
            docker compose -f "${dir_projeto}/docker-compose.yml" pull
            ;;    
        logs)
            docker compose -f "${dir_projeto}/docker-compose.yml" logs --tail "$linhas"
            ;;
        *)
            echo "Erro: Ação ${acao} inválida. Use: up, down, restart ou logs." >&2
            return 1
            ;;
    esac
}

cmd_select() {
    local id="$1"
    local arquivo_json="./data/./data/projeto.json"

    local nome_projeto
    nome_projeto=$(grep -E "\"id\": *${id}," "$arquivo_json" | sed -E 's/.*"projeto": *"([^"]+)".*/\1/')

    if [[ -z "$nome_projeto" ]]; then
        echo "Erro: Projeto com ID '$id' não encontrado." >&2
        return 1
    fi
    
    echo "$nome_projeto" > ./data/projetoatual.txt
    echo "${nome_projeto} selecionado"

}

# --- CORE COMMAND HANDLERS ---
cmd_ps() {
    echo "📋 Listando todos os contêineres ativos (docker ps)..."
    # This command is global and doesn't need directory traversal for basic listing
    docker ps
    echo "✅ Listagem concluída."
}

cmd_psall() {
    echo "📋 Listando todos os contêineres ativos (docker ps -a)..."
    # This command is global and doesn't need directory traversal for basic listing
    docker ps -a
    echo "✅ Listagem concluída."
}

cmd_up() {
    echo "🚀 Iniciando e construindo o serviços (docker compose up -d)..."
    # We use 'docker compose' which is the modern command
    gerenciar_projeto_compose "up"
}

cmd_down() {
    echo "🛑 Parando todos os serviços (docker compose stop)..."
    gerenciar_projeto_compose "down"
}

# 3. stop: Para todos os serviços
cmd_stop() {
    echo "🛑 Parando todos os serviços (docker compose stop)..."
    gerenciar_projeto_compose "stop"
}

cmd_start() {
    echo "🟢 Iniciando todos os serviços parados (docker compose start)..."
    gerenciar_projeto_compose "start"
}

cmd_restart() {
    echo "🟢 Iniciando todos os serviços parados (docker compose start)..."
    gerenciar_projeto_compose "start"
}

cmd_pull() {
    echo "🟢 Atualiza as imagens - latest"
    gerenciar_projeto_compose "pull"
}

cmd_update() {
    echo "🟢 pull + down + up"
    gerenciar_projeto_compose "pull"
    gerenciar_projeto_compose "down"
    gerenciar_projeto_compose "up"
}

cmd_logs() {
    local linhas="${3:-10}"
    gerenciar_projeto_compose "logs" "$linhas"
}

cmd_list() {
    # 1. Initial check and project finding
    find_projects
}

# 2. Main command dispatcher
case "$1" in
    projetos)
        find_projects
        ;;
    select)
        cmd_select "$2"
        ;;    
    up)
        cmd_up
        ;;
    down)
        cmd_down
        ;;
    ps)
        cmd_ps
        ;;
    psall)
        cmd_psall
        ;;    
    stop)
        cmd_stop
        ;;
    start)
        cmd_start
        ;;
    restart)
        cmd_restart
        ;;
    logs)
        cmd_logs "$2"
        ;;
    pull)
        cmd_pull
        ;;
    update)
        cmd_pull
        ;;    
    *)
        echo "--------------------------------------------------------------------"
        echo "🚫 Uso: ShellBot <comando> [OPÇÕES...]"
        echo "Comandos disponíveis:"
        echo "  projetos    : Lista todos os projeto e atualiza a lista"
        echo "  select      : selecionao projeto atual + ID projeto"
        echo "  ps          : Lista todos os contêineres (global)."
        echo "  up          : docker compose up"
        echo "  down        : docker compose down"
        echo "  start       : docker compose start"
        echo "  restart     : docker compose restart"
        echo "  stop        : docker compose stop"
        echo "  logs        : docker compose logs -tail <N>"
        echo "  pull        : docker compose pull"
        echo "  update      : docker compose pull, stop, up"
        echo "--------------------------------------------------------------------"
        echo "  Projeto selecionado:  $(cat ./data/projetoatual.txt)"
        exit 1
        ;;
esac