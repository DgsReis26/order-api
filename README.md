# Order & Coupons API

API REST em FastAPI + SQLAlchemy para pedidos, cupons de desconto e controle de status.

## Como rodar

### Localmente
```bash
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
uvicorn app.main:app --reload
python -m pytest -v