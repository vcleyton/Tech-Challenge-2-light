# 🚀 Bovespa Data Ingestion Pipeline

Este repositório contém a camada de **Ingestão de Dados** desenvolvida para o Tech Challenge. O foco do projeto é a extração automatizada de dados históricos da B3 (Bolsa de Valores Brasileira) e seu armazenamento estruturado em um Data Lake na AWS.

## 📁 Estrutura do Projeto

```
├── scripts/
│   └── ingestion_to_s3.py    # Script principal de extração e upload (Python)
├── venv/                     # Ambiente virtual (ignorado pelo Git)
├── .env                      # Credenciais sensíveis (AWS_ACCESS_KEY, etc)
├── .env.example              # Modelo para variáveis de ambiente
├── .gitignore                # Ignora arquivos sensíveis e de ambiente            
├── README.md                 # Documentação do projeto
└── requirements.txt          # Dependências (Pandas, YFinance, Boto3)
```

## 🛠️ Tecnologias Utilizadas

- **Linguagem:** Python 3.12+
- **Data Source:** yfinance (Yahoo Finance API)
- **Processamento:** Pandas e PyArrow (Geração de arquivos Parquet)
- **Cloud Storage:** Amazon S3 (Camada Raw)  
- **SDK AWS:** Boto3  
- **Segurança:** python-dotenv para gestão de secrets

## ⚙️ Configuração e Execução

### 1. Pré-requisitos
- Python 3.x instalado  
- Conta AWS com um Bucket S3 criado  
- Usuário IAM com permissões de `s3:PutObject`

### 2. Instalação
Clone o repositório e configure o ambiente virtual:

```bash
# Criar ambiente virtual
python -m venv venv

# Ativar ambiente (Windows)
venv\Scripts\activate

# Ativar ambiente (Linux/macOS)
source venv/bin/activate

# Instalar dependências
pip install -r requirements.txt
```

### 3. Variáveis de Ambiente

Crie um arquivo .env na raiz do projeto:

```bash
AWS_ACCESS_KEY_ID=SEU_ACCESS_KEY
AWS_SECRET_ACCESS_KEY=SEU_SECRET_KEY
AWS_REGION=sa-east-1
BUCKET_NAME=nome-do-seu-bucket
```

### 4. Execução

Execute o script para iniciar a carga no S3:

```bash
python scripts/ingestion_to_s3.py
```

## 📊 Arquitetura e Particionamento

Os dados são convertidos para o formato Apache Parquet, otimizando o consumo de storage e a velocidade de leitura para ferramentas de Big Data.

A estratégia de Particionamento Diário Real organiza os dados no S3 da seguinte forma:

```
s3://{BUCKET_NAME}/raw/date=YYYY-MM-DD/{TICKER}.parquet
```


### Benefícios desta Arquitetura:

- **Custo-Eficiência:** O Amazon Athena realiza o Partition Pruning, lendo apenas as pastas necessárias para cada query.
- **Escalabilidade:** O pipeline está preparado para receber novas datas e tickers sem necessidade de reprocessar dados antigos.
- **Governança:** A estrutura clara de pastas facilita a auditoria e a manutenção do Data Lake.