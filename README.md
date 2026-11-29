# Order & Coupons API

API REST desenvolvida com **Python**, **FastAPI** e **Pydantic** para gerenciamento de pedidos e aplicação automática de descontos por cupons.

O projeto utiliza **SQLite** para persistência de dados e **SQLAlchemy** como ORM para interação com o banco de dados. Também conta com testes automatizados utilizando **Pytest**.

## Tecnologias utilizadas

- Python
- FastAPI
- Pydantic
- SQLAlchemy
- SQLite
- Pytest
- HTTPX

## Funcionalidades

- Criação de pedidos.
- Listagem de pedidos.
- Consulta de pedidos por ID.
- Exclusão de pedidos.
- Aplicação de cupons de desconto.
- Cálculo automático de subtotal, desconto e valor total.
- Consulta de cupons disponíveis.
- Persistência de pedidos e cupons em banco de dados SQLite.
- Validação de dados com Pydantic.
- Testes automatizados com Pytest.

## Estrutura do projeto

```text
order-api/
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── database.py
│   ├── db_models.py
│   ├── models.py
│   └── coupons.py
├── tests/
│   └── test_orders.py
├── requirements.txt
└── README.md
```

### Organização dos módulos

- `main.py`: configuração da API e definição dos endpoints.
- `database.py`: configuração do banco SQLite e das sessões SQLAlchemy.
- `db_models.py`: modelos das tabelas do banco de dados.
- `models.py`: modelos Pydantic para validação e respostas da API.
- `coupons.py`: lógica de consulta e cálculo dos descontos.
- `tests/test_orders.py`: testes automatizados das funcionalidades.

## Como executar o projeto

### 1. Clonar o repositório

```bash
git clone https://github.com/DgsReis26/order-api.git
cd order-api
```

### 2. Criar e ativar o ambiente virtual

**Windows (PowerShell):**

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**Linux / macOS:**

```bash
python -m venv .venv
source .venv/bin/activate
```

### 3. Instalar as dependências

```bash
python -m pip install -r requirements.txt
```

### 4. Iniciar o servidor

```bash
uvicorn app.main:app --reload
```

A documentação interativa da API estará disponível em:

[http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

## Endpoints

| Método | Endpoint | Descrição |
|---|---|---|
| GET | `/health` | Verifica o estado da API |
| POST | `/orders` | Cria um pedido |
| GET | `/orders` | Lista todos os pedidos |
| GET | `/orders/{order_id}` | Consulta um pedido por ID |
| DELETE | `/orders/{order_id}` | Exclui um pedido |
| GET | `/coupons` | Lista os cupons disponíveis |

## Cupons disponíveis

| Cupom | Tipo | Desconto |
|---|---|---|
| SAVE10 | Percentual | 10% |
| OFF20 | Fixo | 20.00 |

- `SAVE10`: aplica 10% de desconto sobre o subtotal.
- `OFF20`: aplica desconto fixo de 20.00, limitado ao valor do subtotal.
- Cupons inválidos retornam `400 Bad Request`.
- Os códigos são normalizados para maiúsculas antes da consulta.

Os cupons são cadastrados automaticamente no banco de dados caso ainda não existam.

## Banco de dados

O projeto utiliza **SQLite** com **SQLAlchemy** para armazenar pedidos e cupons.

O banco de dados é criado automaticamente durante a inicialização da aplicação, caso ainda não exista.

Os dados permanecem salvos após o encerramento e a reinicialização do servidor.

O arquivo do banco de dados (`orders.db`) é gerado automaticamente e não é enviado ao GitHub, pois está incluído no `.gitignore`.

## Testes automatizados

Para executar os testes, utilize:

```bash
python -m pytest -v
```

A suíte de testes verifica funcionalidades como:

- Verificação de saúde da API.
- Criação de pedidos com e sem cupons.
- Cálculo de descontos percentuais e fixos.
- Validação de cupons inválidos.
- Validação dos dados de entrada.
- Consulta e exclusão de pedidos.
- Listagem de cupons disponíveis.

**Status atual:** 14 testes automatizados aprovados.

---

## Autor

**Douglas Reis**

GitHub: [@DgsReis26](https://github.com/DgsReis26)

Desenvolvido como projeto de estudo em desenvolvimento Backend com Python.
