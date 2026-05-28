# Wallet API

Асинхронный REST API сервис для управления балансом кошелька.

---

## Стек

* FastAPI
* PostgreSQL
* QLAlchemy (async)
* Asyncpg
* Docker / Docker Compose
* Pytest

--- 

## Функционал

* Получение баланса кошелька
* Пополнение (DEPOSIT)
* Списание (WITHDRAW)
* Проверка недостатка средств
* Поддержка конкурентных запросов

---

## Запуск проекта

1. Клонировать проект
```
git clone <repo_url>
cd my_wallet
```
2. Запустить контейнеры
```
docker compose up --build
```
API будет доступен по адресу:

```
http://localhost:8000
```

Swagger:
```
http://localhost:8000/docs
```

---

## Запуск тестов

Запуск всех тестов:

```
docker compose run --rm app pytest -q
```

## API

Получить кошелек
```
GET /api/v1/wallets/{wallet_id}
```
Выполнить операцию
```
POST /api/v1/wallets/{wallet_id}/operation
```

Пример body:

```
{
  "operation_type": "DEPOSIT",
  "amount": 1000
}
```
или

```
{
  "operation_type": "WITHDRAW",
  "amount": 500
}
```