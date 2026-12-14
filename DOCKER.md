neste exemplo todos o seus serviço estão com docker-compose.yml em:

~/services/app0/docker-compose.yml
~/services/app1/docker-compose.yml
~/services/app2/docker-compose.yml
~/services/app3/docker-compose.yml

criar um bot e token
https://canaltech.com.br/apps/como-criar-um-bot-no-telegram-botfather/

criar uma pasta para o Telegram-to-docker

ex: mkdir p ~/services/docker ~/services/docker/data

cd ~/services/docker 

cria um arquivo .env, nano|vi .env

``` ENV
PATH_BASE=/app/server
TELEGRAM_TOKEN=YOUR-TELEGRAM-TOKEN  
```

nano|vi docker-compose.yml

``` yaml

services:
  shellbot_orchestrator:
    image: hassegawa/telegram-to-docker:main

    env_file: 
      - .env
  
    volumes:
      - /home/USER/services:/app/server
      - ./data:/app/data
      # ESSENCIAL: Mapeia o Docker socket do host para que o container possa rodar comandos docker/docker compose
      - /var/run/docker.sock:/var/run/docker.sock
    
    # Não é estritamente necessário, mas garante que o container tenha privilégios 
    # para executar comandos docker/docker compose
    privileged: true

```

docker compose up -d