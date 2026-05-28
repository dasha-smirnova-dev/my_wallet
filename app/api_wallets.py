from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.exceptions import InsufficientFunds, WalletNotFound
from app.schemas.wallet import WalletOperationRequest, WalletResponse
from db.database import get_session
from services.wallet_service import WalletService

router = APIRouter(prefix="/api/v1/wallets", tags=["wallets"])


@router.get("/{wallet_id}")
async def get_wallet(
    wallet_id: UUID,
    session: AsyncSession = Depends(get_session),
):
    try:
        wallet = await WalletService.get_wallet(session, wallet_id)

        return WalletResponse(wallet_id=wallet.id, balance=wallet.balance)

    except WalletNotFound:
        raise HTTPException(
            status_code=404,
            detail="Wallet not Found",
        )


@router.post("/{wallet_id}/operation")
async def wallet_operation(
    wallet_id: UUID,
    payload: WalletOperationRequest,
    session: AsyncSession = Depends(get_session),
):
    try:
        wallet = await WalletService.operate(
            session=session,
            wallet_id=wallet_id,
            operation_type=payload.operation_type,
            amount=payload.amount,
        )

        return WalletResponse(
            wallet_id=wallet.id,
            balance=wallet.balance,
        )

    except WalletNotFound:
        raise HTTPException(
            status_code=404,
            detail="Wallet not found",
        )

    except InsufficientFunds:
        raise HTTPException(status_code=400, detail="Insufficient funds")
