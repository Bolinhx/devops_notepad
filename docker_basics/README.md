# Projeto Docker Basics: Aplicação Web com Python e Redis

Este projeto é um exercício prático para demonstrar os fundamentos da containerização de uma aplicação web multi-serviço usando Docker e Docker Compose.

O objetivo desse exercicio foi aprender na prática a empacotar uma aplicação e suas dependências, orquestrar múltiplos contêineres e gerenciar o ciclo de vida do desenvolvimento de forma eficiente e replicável.

## Tecnologias Utilizadas
* **Docker:** Para a containerização da aplicação.
* **Docker Compose:** Para orquestrar os contêineres da aplicação web e do banco de dados.
* **Python:** Linguagem de programação da aplicação web.
* **Flask:** Micro-framework web para Python.
* **Redis:** Banco de dados em memória, utilizado como nosso contador.

## Conceitos Abordados
Neste projeto, exploramos os seguintes conceitos fundamentais do Docker:
-   **Criação de um `Dockerfile`:** A "receita" para construir uma imagem customizada para nossa aplicação Python.
-   **Construção de Imagens (`docker build`):** O processo de transformar o `Dockerfile` em uma imagem executável.
-   **Orquestração com `docker-compose.yml`:** Definição de múltiplos serviços (`web` e `db`), suas redes e volumes de forma declarativa.
-   **Rede entre Contêineres:** Como o serviço `web` consegue encontrar e se comunicar com o serviço `redis-server` usando seus nomes.
-   **Persistência de Dados com `Volumes`:** Garantindo que os dados do nosso Redis não se percam quando os contêineres são recriados.
-   **Desenvolvimento Ágil com `Bind Mounts`:** Mapeando o código-fonte local para dentro do contêiner, permitindo que alterações sejam refletidas em tempo real sem a necessidade de reconstruir a imagem.
-   **Otimização de Build com `.dockerignore`:** Evitando que arquivos e pastas desnecessários sejam copiados para o contexto do build.

## Como Executar o Projeto

Para subir este ambiente em sua máquina local, siga os passos abaixo.

### Pré-requisitos
* Git
* Docker
* Docker Compose (geralmente instalado como um plugin do Docker, executado com `docker compose`)

### Passos para Execução
1.  **Clone o repositório `devops_notepad`:**
    ```bash
    git clone [https://github.com/seu-usuario/devops_notepad.git](https://github.com/seu-usuario/devops_notepad.git)
    ```

2.  **Navegue até o diretório do projeto:**
    ```bash
    cd devops_notepad/docker_basics
    ```

3.  **Suba os contêineres com Docker Compose:**
    O comando `--build` garante que a imagem da sua aplicação será construída a partir do `Dockerfile`.
    ```bash
    docker compose up --build
    ```

4.  **Acesse a aplicação:**
    Abra seu navegador e acesse [http://localhost:8080](http://localhost:8080). Você verá um contador de visitas. Atualize a página para vê-lo incrementar.

5.  **Para parar o ambiente:**
    No terminal onde os serviços estão rodando, pressione `Ctrl + C`. Para remover os contêineres e a rede, execute:
    ```bash
    docker compose down
    ```

## Estrutura do Projeto
```
docker_basics/
├── app/
│   ├── app.py           # O código da aplicação Flask
│   └── requirements.txt # As dependências Python
├── Dockerfile           # A receita para construir a imagem da aplicação web
├── docker-compose.yml   # O arquivo de orquestração dos serviços
├── .gitignore           # Arquivos e pastas a serem ignorados pelo Git
└── README.md            # Esta documentação
```