import asyncio
import pytest


@pytest.mark.asyncio
async def test_get_wallet(client, wallet):
    response = await client.get(f"/api/v1/wallets/{wallet.id}")

    assert response.status_code == 200
    assert response.json()["wallet_id"] == str(wallet.id)


@pytest.mark.asyncio
async def test_deposit(client, wallet):
    response = await client.post(
        f"/api/v1/wallets/{wallet.id}/operation",
        json={"operation_type": "DEPOSIT", "amount": 1000},
    )

    assert response.status_code == 200
    assert response.json()["balance"] == 1000


@pytest.mark.asyncio
async def test_withdraw(client, wallet):
    await client.post(
        f"/api/v1/wallets/{wallet.id}/operation",
        json={"operation_type": "DEPOSIT", "amount": 1000},
    )

    response = await client.post(
        f"/api/v1/wallets/{wallet.id}/operation",
        json={"operation_type": "WITHDRAW", "amount": 400},
    )

    assert response.status_code == 200
    assert response.json()["balance"] == 600


@pytest.mark.asyncio
async def test_insufficient_funds(client, wallet):
    response = await client.post(
        f"/api/v1/wallets/{wallet.id}/operation",
        json={"operation_type": "WITHDRAW", "amount": 999999},
    )

    assert response.status_code == 400
    assert response.json()["detail"] == "Insufficient funds"


@pytest.mark.asyncio
async def test_concurrent_deposits(client, wallet):

    async def deposit():
        return await client.post(
            f"/api/v1/wallets/{wallet.id}/operation",
            json={"operation_type": "DEPOSIT", "amount": 100},
        )

    tasks = [deposit() for _ in range(10)]
    await asyncio.gather(*tasks)

    response = await client.get(f"/api/v1/wallets/{wallet.id}")

    assert response.status_code == 200
    assert response.json()["balance"] == 1000
