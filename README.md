# 🏗️ Data Lakehouse com LocalStack

Arquitetura medallion completa (Bronze → Silver → Gold) usando LocalStack para simular AWS S3, orquestrada pelo Control-M com metadados no Supabase.

## 🛠️ Stack
`Python 3.11` `PySpark` `LocalStack` `Supabase/PostgreSQL` `Control-M` `Docker` `Linux`

## 🏗️ Camadas
| Camada | Descrição |
|--------|-----------|
| 🟤 Bronze | Dados brutos com metadados de ingestão |
| ⚪ Silver | Dados limpos e normalizados |
| 🟡 Gold | Agregações para consumo analítico |

## ⚙️ Como Rodar
```bash
git clone https://github.com/RafaGarciaDev/data-lakehouse-localstack.git
cd data-lakehouse-localstack
docker-compose up -d
python src/lakehouse.py
```

## 🧪 Testes
```bash
pytest tests/ -v
```

## 📌 Funcionalidades
- ✅ Arquitetura medallion Bronze/Silver/Gold
- ✅ Remoção automática de registros inválidos no Silver
- ✅ Agregações analíticas no Gold
- ✅ LocalStack simulando AWS S3 localmente
- ✅ Orquestração via Control-M
