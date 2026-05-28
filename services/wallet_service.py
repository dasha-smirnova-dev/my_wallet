from uuid import UUID

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.exceptions import InsufficientFunds, WalletNotFound
from app.schemas.wallet import OperationType
from db.models import Wallet


class WalletService:

    @staticmethod
    async def get_wallet(
        session: AsyncSession,
        wallet_id: UUID,
    ) -> Wallet:

        wallet = await session.get(
            Wallet,
            wallet_id,
        )

        if wallet is None:
            raise WalletNotFound()

        return wallet

    @staticmethod
    async def operate(
        session: AsyncSession,
        wallet_id: UUID,
        operation_type: OperationType,
        amount: int,
    ) -> Wallet:

        async with session.begin():

            stmt = (
                select(Wallet).where(Wallet.id == wallet_id).with_for_update()
            )  # решение гонки (row-level locking через SELECT FOR UPDATE в транзакции PostgresQL)

            result = await session.execute(stmt)

            wallet = result.scalar_one_or_none()

            if wallet is None:
                raise WalletNotFound()

            if operation_type == OperationType.DEPOSIT:
                wallet.balance += amount

            elif operation_type == OperationType.WITHDRAW:

                if wallet.balance < amount:
                    raise InsufficientFunds()
                wallet.balance -= amount

        await session.commit()
        await session.refresh(wallet)

        return wallet
