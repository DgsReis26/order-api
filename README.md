# 🚀 Order & Coupons API

API REST desenvolvida com **Python, FastAPI e Pydantic** para gerenciamento de pedidos e aplicação automática de cupons de desconto.

Projeto pessoal desenvolvido para praticar conceitos de desenvolvimento backend, construção de APIs REST, validação de dados e testes automatizados.

## 🛠️ Tecnologias utilizadas

- Python
- FastAPI
- Pydantic
- Pytest
- HTTPX

## ✨ Funcionalidades

- Criação de pedidos.
- Consulta de todos os pedidos.
- Consulta de pedidos por ID.
- Remoção de pedidos.
- Aplicação automática de cupons de desconto.
- Cálculo de subtotal, desconto e valor total.
- Validação de dados.
- Testes automatizados.

## 🎟️ Cupons disponíveis

| Cupom  | Desconto                                      |
| ------ | --------------------------------------------- |
| SAVE10 | 10% sobre o subtotal                          |
| OFF20  | Desconto fixo de 20, limitado ao subtotal     |

## 📂 Estrutura do projeto

```text
order-api/
├── app/
│   ├── main.py
│   ├── models.py
│   └── coupons.py
├── tests/
│   └── test_orders.py
├── requirements.txt
└── README.md
```

## ⚙️ Como executar

### 1. Clone o repositório

```bash
git clone https://github.com/DgsReis26/order-api.git
cd order-api
```

### 2. Crie um ambiente virtual

```bash
python -m venv .venv
```

### 3. Ative o ambiente virtual

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Linux/macOS:

```bash
source .venv/bin/activate
```

### 4. Instale as dependências

```bash
pip install -r requirements.txt
```

### 5. Execute a API

```bash
uvicorn app.main:app --reload
```

A documentação interativa estará disponível em:

[http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

## 🧪 Testes automatizados

Para executar os testes:

```bash
python -m pytest -v
```

## 📌 Observação

Os pedidos são armazenados em memória. Portanto, os dados são reiniciados quando o servidor é encerrado.

## 👨‍💻 Autor

**Douglas Reis**

GitHub: [@DgsReis26](https://github.com/DgsReis26)
