import asyncio
import os

from dotenv import load_dotenv
from solana.keypair import Keypair
from solana.rpc.api import Client
from solana.rpc.async_api import AsyncClient
from solana.system_program import TransferParams, transfer
from solana.transaction import Transaction
from solana.publickey import PublicKey
from solana.rpc.types import TxOpts
from base58 import b58decode, b58encode

load_dotenv()

LAMPORTS = 1_000_000_000
RPC_URL = os.getenv("RPC_URL")
client = Client(RPC_URL)

class SolanaService:

    @staticmethod
    # Генерация нового кошелька
    async def generate_wallet():
        wallet = Keypair.generate()
        full_key_base58 = b58encode(wallet.secret_key).decode()  # 64 байта

        # wallet.public_key - Публичный ключ
        # full_key - Приватный ключ

        return  full_key_base58, str(wallet.public_key)

    @staticmethod
    # Получить публичный ключ из приватного
    async def get_pubkey_from_private_key(secret_key_bytes):
        wallet = Keypair.from_secret_key(secret_key_bytes)
        public_key = str(wallet.public_key)

        return public_key

    @staticmethod
    async def convert_to_bytes(base58_private_key: str):
        secret_key_bytes = b58decode(base58_private_key)
        return secret_key_bytes

    @staticmethod
    # Получение баланс по паблик ключу
    async def get_balance(full_key_bytes):
        wallet = Keypair.from_secret_key(full_key_bytes)
        pubkey = PublicKey(str(wallet.public_key))  # solana-py PublicKey
        res = client.get_balance(pubkey)
        sol_balance = res.value / LAMPORTS
        return sol_balance

    @staticmethod
    async def send_sol(full_key_bytes, recipient_address, amount_sol):
        wallet = Keypair.from_secret_key(full_key_bytes)
        sender_pubkey = wallet.public_key
        recipient_pubkey = PublicKey(recipient_address)
        lamports = int(amount_sol * LAMPORTS)

        txn = Transaction()
        txn.add(
            transfer(
                TransferParams(
                    from_pubkey=sender_pubkey,
                    to_pubkey=recipient_pubkey,
                    lamports=lamports
                )
            )
        )
        async with AsyncClient(RPC_URL) as client:
            resp = await client.send_transaction(txn, wallet)

        return resp



