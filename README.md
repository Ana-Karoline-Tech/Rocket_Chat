# 🚀 Rocket Chat

Rocket Chat é uma interface de chat moderna construída com **Streamlit** que permite a interação com Modelos de Linguagem (LLMs) hospedados localmente através do **Ollama**.

## 📋 Sobre o Projeto

O objetivo deste projeto é fornecer uma interface simples e intuitiva, semelhante ao Claude ou ChatGPT, para interagir com modelos de IA locais. A comunicação com a LLM é feita de forma robusta utilizando a biblioteca `requests`, seguindo uma arquitetura limpa que separa a interface (Views) da lógica de comunicação (Drivers).

## 🛠️ Tecnologias Utilizadas

*   **Python 3.11+**
*   **Streamlit**: Para a interface do usuário.
*   **Requests**: Para comunicação HTTP com a API do Ollama.
*   **Ollama**: Para execução local de modelos de IA.

## 📁 Estrutura do Projeto

```text
projmod3/
├── main.py              # Ponto de entrada e configuração do Streamlit
├── src/
│   ├── drivers/
│   │   └── ollama_driver.py  # Driver de comunicação com a API do Ollama
│   └── views/
│       └── chat_view.py      # Componentes visuais e lógica da interface
└── prompt.txt           # Definição dos requisitos do projeto
```

## 🚀 Como Executar

### 1. Pré-requisitos

*   Ter o **Ollama** instalado e rodando em sua máquina.
*   Certifique-se de que o servidor do Ollama está acessível (o driver padrão aponta para `http://localhost:3001`).

### 2. Instalação das Dependências

Clone o repositório e instale as bibliotecas necessárias:

```bash
pip install -r requirements.txt
```

### 3. Iniciando a Aplicação

Para rodar o Rocket Chat, utilize o comando:

```bash
streamlit run main.py
```

## ⚙️ Configuração do Driver

O driver do Ollama está configurado por padrão para:
*   **URL Base**: `http://localhost:3001`
*   **Endpoint**: `/generate`

Caso sua instância do Ollama esteja em outra porta (o padrão do Ollama costuma ser `11434`) ou utilize outro endpoint (como `/api/generate`), você pode ajustar essas configurações no arquivo `src/drivers/ollama_driver.py`.

## 🧑‍💻 Autor

Desenvolvido como parte de um desafio de programação Python com foco em Streamlit e integração de APIs.
