# GitHub Data Pipeline: Extraction & Repository Automation

Este projeto é um pipeline de dados (ETL) que consome a API do GitHub para analisar as linguagens de programação utilizadas por empresas (como Amazon e Netflix) e automatiza a criação de novos repositórios de análise.

## 🚀 Funcionalidades

  * **Extração:** Coleta de dados de repositórios públicos via GitHub API.
  * **Transformação:** Processamento de dados brutos e contagem de linguagens usando `Pandas`.
  * **Carga (Load):** Salvamento local em `.csv` e upload automatizado para um novo repositório no GitHub.
  * **Automação:** Criação dinâmica de repositórios e gerenciamento de arquivos via métodos HTTP (`GET`, `POST`, `PUT`).

## 🛠️ Tecnologias Utilizadas

  * **Python 3.x**
  * **Pandas:** Para manipulação e estruturação dos dados.
  * **Requests:** Para comunicação com a API REST do GitHub.
  * **Python-dotenv:** Para gerenciamento seguro de variáveis de ambiente.

## 📋 Pré-requisitos

Antes de começar, você precisará de um **Personal Access Token (PAT)** do GitHub.

1.  Vá em *Settings \> Developer Settings \> Personal access tokens*.
2.  Garanta as permissões de `repo` para que o script possa criar repositórios e subir arquivos.

## 🔧 Instalação e Configuração

1.  **Clone o repositório:**

    ```bash
    git clone https://github.com/seu-usuario/nome-do-repo.git
    cd nome-do-repo
    ```

2.  **Crie um ambiente virtual e instale as dependências:**

    ```bash
    python -m venv venv
    source venv/bin/activate  # No Windows: venv\Scripts\activate
    pip install -r requirements.txt
    ```

3.  **Configure suas credenciais (Segurança):**
    Crie um arquivo `.env` na raiz do projeto e adicione seu token:

    ```text
    API_KEY=seu_token_aqui_ghp_xxxxxxxxxxxx
    ```

    > **Nota:** O arquivo `.env` está listado no `.gitignore` para evitar que suas chaves privadas sejam expostas publicamente.

## 📖 Como usar

O script principal realiza o fluxo completo:

1.  Instancia a classe `DadosRepositorios` para buscar dados da Amazon/Netflix.
2.  Gera DataFrames com as linguagens encontradas.
3.  Salva os resultados na pasta `dados/`.
4.  Usa a classe `ManipulaRepositorios` para criar um novo repo no seu perfil e fazer o upload dos CSVs.

<!-- end list -->

```python
python main.py
```