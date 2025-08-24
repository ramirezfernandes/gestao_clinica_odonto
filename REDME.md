# Sistema de Gestão para Clínica Odontológica (CLI)

![Python](https://img.shields.io/badge/Python-3.8%2B-blue.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)

Este é um sistema simples de gerenciamento para uma clínica odontológica, desenvolvido em Python e operado totalmente via linha de comando (Command-Line Interface - CLI). O projeto foi criado para demonstrar conceitos fundamentais de programação, como modularização, manipulação de dados em memória e interação com o usuário em um ambiente de terminal.

## 📋 Funcionalidades

O sistema é dividido em dois módulos principais:

### 🧑‍🤝‍🧑 Gerenciamento de Pacientes
-   **Adicionar:** Cadastra um novo paciente com nome e telefone.
-   **Listar:** Exibe todos os pacientes ativos no sistema.
-   **Atualizar:** Permite editar o nome e o telefone de um paciente existente.
-   **Inativar:** Realiza uma remoção lógica ("soft delete"), marcando um paciente como inativo sem apagar seu registro do sistema.

### 📅 Gerenciamento de Consultas
-   **Agendar:** Marca uma nova consulta para um paciente ativo.
-   **Listar:** Mostra um histórico completo de todas as consultas (agendadas, realizadas, canceladas).
-   **Marcar como Realizada:** Altera o status de uma consulta `agendada` para `realizada`.
-   **Cancelar:** Altera o status de uma consulta `agendada` para `cancelada`.

## 📂 Estrutura do Projeto

O código é organizado de forma modular para separar as responsabilidades:

```
clinica_odontologica/
|
├── main.py                      # Ponto de entrada, menus e lógica de navegação
├── gerenciador_pacientes.py     # Módulo com todas as funções para manipular pacientes
├── gerenciador_consultas.py     # Módulo com todas as funções para manipular consultas
└── README.md                    # Este arquivo
```

## 🛠️ Pré-requisitos

Para executar este projeto, você precisará ter instalado:

-   [Python](https://www.python.org/downloads/) (versão 3.8 ou superior)

## 🚀 Instalação e Execução

Siga os passos abaixo para configurar e rodar o projeto em sua máquina local.

1.  **Clone o repositório ou faça o download dos arquivos**
    Se estiver usando Git, clone o repositório:
    ```bash
    git clone https://URL_DO_SEU_REPOSITORIO.git
    ```
    Caso contrário, apenas baixe e descompacte os arquivos em uma pasta de sua preferência.

2.  **Navegue até o diretório do projeto**
    ```bash
    cd clinica_odontologica
    ```

3.  **(Opcional, mas recomendado) Crie e ative um ambiente virtual**
    Um ambiente virtual isola as dependências do seu projeto.
    
    * **Para criar:**
        ```bash
        python -m venv venv
        ```
    * **Para ativar:**
        -   No Windows:
            ```bash
            .\venv\Scripts\activate
            ```
        -   No macOS/Linux:
            ```bash
            source venv/bin/activate
            ```

4.  **Execute o programa**
    Para iniciar o sistema, execute o arquivo `main.py` a partir do seu terminal:
    ```bash
    python main.py
    ```
    A partir daí, basta seguir as instruções apresentadas nos menus interativos.

## ✒️ Autor

Desenvolvido por **[Ramirez Pereira]**.

## 📄 Licença

Este projeto está licenciado sob a Licença MIT.

## Requisitos TP1 

| Requisito	| Onde é Cumprido no Código |
| --------------------------------------- | ---------------------------------------------- |
| 1. Adicionar itens em uma lista         | Funções adicionar_paciente() e agendar_consulta() nos módulos gerenciador_pacientes e gerenciador_consultas, respectivamente.|
| 2. Exibir itens de uma lista            | Funções listar_pacientes() e listar_consultas(). Elas foram aprimoradas para oferecer listagens simples ou filtradas (por status de atividade ou de consulta). |
| 3. Remover itens de uma lista           | Funções remover_paciente() e cancelar_consulta(), que implementam o conceito de "soft delete" alterando o status do item. |
| 4. Marcar itens como concluídos         | A função marcar_consulta_realizada() altera o status para 'realizada'. A função remover_paciente() também cumpre um papel análogo ao "inativar" um registro. |
| 5. Utilização de loops (for e/ou while) | while: Usado em main.py para manter os menus (main, menu_pacientes, menu_consultas e submenus) em execução contínua.<br>for: Usado nos módulos gerenciador_ para iterar sobre as listas de pacientes e consultas. |
| 6. Menu de opções para chamar funções   | Implementado no arquivo main.py, que centraliza a interação com o usuário e chama as funções dos outros módulos com base na escolha. | 
| 7. Menu de opções usando loops          | As funções de menu em main.py (menu_pacientes, menu_consultas, etc.) são todas construídas dentro de um loop while True, permitindo múltiplas ações sem reiniciar o programa. | 
| 8. Funções com argumentos e keywords    | Argumentos posicionais: _encontrar_paciente_por_id(id_paciente).<br>Keyword arguments: listar_pacientes(incluir_inativos=False) e listar_consultas(filtro_status=None), permitindo chamadas mais flexíveis. |
| 9. Uso de listas para armazenar dados   | As listas pacientes = [] e consultas = [] são as estruturas de dados centrais, declaradas no início dos seus respectivos módulos gerenciadores. |
| 10. Documentação com DocStrings         | Todas as funções criadas nos três arquivos (main.py, gerenciador_pacientes.py, gerenciador_consultas.py) possuem DocStrings explicando seus objetivos. |