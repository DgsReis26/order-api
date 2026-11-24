# Order & Coupons API

RESTful API construída com **FastAPI** e **Pydantic** para gestão de pedidos em memória com cálculo automático de descontos via cupões, organizada em módulos e acompanhada de suíte de testes automatizados com **pytest**.

## Estrutura do Projeto

```text
order-api/
├── app/
│   ├── __init__.py
│   ├── main.py       # Endpoints da API e gestão em memória
│   ├── models.py     # Modelos Pydantic (OrderCreate, OrderResponse)
│   └── coupons.py    # Regras e cálculo de descontos por cupão
├── tests/
│   └── test_orders.py
└── README.md
```

## Como Executar

1. **Criar e ativar o ambiente virtual:**

```bash
python -m venv .venv
# Windows (PowerShell):
.\.venv\Scripts\Activate.ps1
# Linux / macOS:
source .venv/bin/activate
```

2. **Instalar dependências:**

```bash
pip install fastapi uvicorn pytest httpx
```

3. **Iniciar o servidor:**

```bash
uvicorn app.main:app --reload
```

A documentação interativa fica disponível em `http://127.0.0.1:8000/docs`.

## Endpoints Principais

* `GET /health` — Verifica o estado da API (`{"status": "ok"}`).
* `POST /orders` — Cria um pedido (`201 Created`) e calcula `subtotal`, `discount` e `total`.
* `GET /orders` — Lista todos os pedidos.
* `GET /orders/{order_id}` — Obtém um pedido específico (`404` se não existir).
* `DELETE /orders/{order_id}` — Remove um pedido (`204 No Content`).

## Cupões Disponíveis

* `SAVE10` — Desconto percentual de **10%** sobre o `subtotal`.
* `OFF20` — Desconto fixo de **20.0** (limitado ao valor do `subtotal`).
* Códigos inválidos devolvem `400 Bad Request` (`Invalid coupon code`).

## Testes Automatizados

Com o ambiente virtual ativo na raiz do projeto, executa:

```bash
python -m pytest -v
```

> **Nota:** A persistência é feita em memória (`orders_db`), pelo que os dados são reiniciados quando o servidor ou a suíte de testes são executados.