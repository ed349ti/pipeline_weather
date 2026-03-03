🌦️ Weather Data Pipeline

Pipeline de ingestão de dados meteorológicos utilizando API pública, estruturado com foco em boas práticas de Engenharia de Dados.

📌 Objetivo

Construir um pipeline simples e escalável para:

Extrair dados meteorológicos via API

Armazenar dados brutos em formato JSON (camada bronze)

Estruturar o projeto com organização profissional

Preparar base para evolução para camadas silver e gold

🏗️ Arquitetura

Este projeto segue o conceito de arquitetura em camadas (inspirado no modelo Medallion):

data/
 └── raw/           # Camada Bronze (dados brutos da API)

src/
 └── extract_data.py

Camadas

Bronze
Armazena os dados exatamente como retornados pela API, sem transformação.

Silver (planejado)
Limpeza, normalização e estruturação dos dados.

Gold (planejado)
Dados prontos para análise, dashboards ou consumo analítico.

🔌 Fonte de Dados

Os dados são coletados da API da OpenWeather:

Endpoint: Current Weather Data

Cidade: Rio de Janeiro - BR

Unidade: Celsius

🛠️ Tecnologias Utilizadas

Python 3

requests

logging

json

pathlib

Git

GitHub

uv (gerenciamento de ambiente)

📂 Estrutura do Projeto
pipeline_weather/
│
├── data/
│   └── raw/
│       └── weather_data.json
│
├── src/
│   └── extract_data.py
│
├── .gitignore
└── README.md
🚀 Como Executar o Projeto
1️⃣ Clonar o repositório
git clone git@github.com:SEU_USUARIO/pipeline_weather.git
cd pipeline_weather
2️⃣ Criar ambiente virtual (usando uv)
uv venv
uv sync
3️⃣ Executar o pipeline
uv run src/extract_data.py

Após execução bem-sucedida, o arquivo JSON será salvo em:

data/raw/weather_data.json
📊 Logging

O projeto utiliza o módulo logging para registrar:

Sucesso na extração

Erros de requisição

Exceções inesperadas

Formato de log:

YYYY-MM-DD HH:MM:SS - LEVEL - Message
🔒 Segurança

A chave da API não deve ser versionada.
Em evolução futura, será utilizada variável de ambiente para armazenar a API_KEY.

📈 Próximos Passos

Implementar camada Silver com pandas

Normalizar JSON para estrutura tabular

Persistir dados em PostgreSQL

Containerizar com Docker

Agendar execução com cron ou orquestrador

Criar dashboard simples para visualização

💡 Motivação

Este projeto faz parte da construção de portfólio focado em Engenharia de Dados, com ênfase em:

Estrutura organizada

Boas práticas

Versionamento

Evolução incremental
