from fastapi import FastAPI

from app.api_wallets import router

app = FastAPI(title="Wallet Service")

app.include_router(router)
