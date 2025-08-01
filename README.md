# Cotação de Moedas com ExchangeRate-API

Este projeto Python consulta a taxa de câmbio do Dólar Americano (USD) para outras moedas, como o Real Brasileiro (BRL), usando a **ExchangeRate-API**. É uma ferramenta simples para obter cotações de moedas em tempo real diretamente do terminal.

---

## Pré-requisitos

Antes de começar, certifique-se de ter os seguintes itens instalados e configurados em sua máquina:

* **Python 3.x:** Você pode baixá-lo em [python.org](https://www.python.org/downloads/).
* Uma **chave de API gratuita** da [ExchangeRate-API](https://www.exchangerate-api.com/). Será necessário criar uma conta no site para gerar sua chave.

---

## Configuração do Projeto (Primeira Vez)

Siga estes passos para configurar o ambiente e as dependências do projeto:

1.  **Clone o Repositório:**
    Se você ainda não clonou este repositório para sua máquina local, faça-o usando o comando:
    ```bash
    git clone [https://github.com/SEU_USUARIO/cotacao_api.git](https://github.com/SEU_USUARIO/cotacao_api.git)
    ```
    *(Lembre-se de substituir `SEU_USUARIO` pelo seu nome de usuário do GitHub e `cotacao_api` pelo nome exato do seu repositório).*

2.  **Navegue até a Pasta do Projeto:**
    Entre no diretório do projeto no seu terminal:
    ```bash
    cd cotacao_api
    ```

3.  **Crie o Ambiente Virtual:**
    É uma boa prática isolar as dependências do projeto em um ambiente virtual. Crie-o com:
    ```bash
    python -m venv venv_bruna
    ```
    *Isso criará uma pasta `venv_bruna` dentro do seu projeto.*

4.  **Ative o Ambiente Virtual:**
    Você precisa ativar o ambiente virtual sempre que for trabalhar no projeto para garantir que as bibliotecas instaladas sejam as do seu ambiente, e não as globais do sistema.

    * **No Windows (CMD ou PowerShell):**
        ```bash
        .\venv_bruna\Scripts\activate
        ```
    * **No macOS/Linux:**
        ```bash
        source venv_bruna/bin/activate
        ```
    *Após ativar, você verá `(venv_bruna)` no início do seu prompt do terminal, indicando que o ambiente está ativo.*

5.  **Instale as Dependências:**
    Com o ambiente virtual ativado, instale as bibliotecas necessárias listadas no `requirements.txt`:
    ```bash
    pip install -r requirements.txt
    ```
    *Caso o `requirements.txt` não exista ou esteja vazio (o que não deveria ocorrer se você seguiu os passos de `pip freeze`), você pode instalar as dependências manualmente:*
    ```bash
    pip install requests python-dotenv
    ```

6.  **Configure a Chave da API:**
    Para manter sua chave de API segura e fora do controle de versão:
    * Crie um arquivo chamado **`.env`** na **raiz do seu projeto** (na mesma pasta de `consulta.py` e `README.md`).
    * Dentro do arquivo `.env`, adicione a seguinte linha, substituindo `SUA_CHAVE_AQUI` pela sua chave real obtida da ExchangeRate-API:
        ```
        API_KEY=SUA_CHAVE_AQUI
        ```
    * **Muito Importante:** O arquivo `.env` já está listado no `.gitignore` do projeto, o que garante que ele **não será enviado** para o GitHub. Isso é crucial para a segurança da sua chave.

---

## Como Rodar o Projeto

Com todas as configurações feitas, você está pronto para obter as cotações:

1.  **Certifique-se de que seu ambiente virtual esteja ativado** (você vê `(venv_bruna)` no prompt do terminal). Se não estiver, ative-o novamente (veja o passo 4 em "Configuração do Projeto").

2.  **Execute o script principal:**
    ```bash
    python consulta.py
    ```

O terminal exibirá a cotação atual do Dólar Americano (USD) para o Real Brasileiro (BRL) e outras moedas de exemplo.

---
