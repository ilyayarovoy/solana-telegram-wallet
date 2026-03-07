import asyncio

from sqlalchemy import select

from app.database.session import AsyncSessionLocal
from app.service.user_service import UserService
from app.repository.user_repository import UserRepository
from app.repository.wallet_repository import WalletRepository
from sol_operation.sol_test import SolanaService

from base58 import b58decode



class WalletService:

    @staticmethod
    async def generate_wallet(tg_id):
        user = await UserService.get_user(tg_id=tg_id)
        if not user:
            raise ValueError("Пользователь не найден")
        private_full_key, public_key = await SolanaService.generate_wallet()

        async with AsyncSessionLocal() as session:
            wallet = await WalletRepository.add_wallet(
                session=session,
                user_id=user.id,
                private_full_key=private_full_key,
                public_key=public_key
            )

            # Добавляем активный кошелек, если еще нет такого
            if not user.active_wallet:
                await UserRepository.update_active_wallet(
                    session=session,
                    user_id=user.id,
                    active_wallet=private_full_key
                )
            return wallet

    @staticmethod
    async def import_exists_wallet(tg_id, user_private_key):
        # Проверяем приватный ключ на валидность
        try:
            secret_key_bytes = await SolanaService.convert_to_bytes(base58_private_key=user_private_key)

        except ValueError as error:
            raise ValueError("Некорректный приватный ключ: не base58")

        if len(secret_key_bytes) != 64:
            raise ValueError("Некорректный приватный ключ: длина должна быть 64 байта")
        else:

            # Получаем из приватного ключа - публичный
            public_key = await SolanaService.get_pubkey_from_private_key(secret_key_bytes=secret_key_bytes)
            sol_balance = await SolanaService.get_balance(full_key_bytes=secret_key_bytes)
            # Получаем user
            user = await UserService.get_user(tg_id=tg_id)

            async with AsyncSessionLocal() as session:
                # Проверка есть ли этот адрес в бд
                result = await WalletRepository.get_exists_wallet(
                    session=session,
                    user_id=user.id,
                    private_full_key=user_private_key
                )
                if result:
                    raise ValueError("Этот адресс уже добавлен")

                wallet = await WalletRepository.add_wallet(
                    session=session,
                    user_id=user.id,
                    private_full_key=user_private_key,
                    public_key=public_key
                )

                # Добавляем активный кошелек, если еще нет такого
                if not user.active_wallet:
                    await UserRepository.update_active_wallet(
                        session=session,
                        user_id=user.id,
                        active_wallet=user_private_key
                    )
                return wallet, sol_balance

    @staticmethod
    async def get_active_wallet(tg_id):
        user = await UserService.get_user(tg_id=tg_id)
        return user.active_wallet

    @staticmethod
    async def get_all_wallets_and_sol_balance_and_active_wallet(tg_id):
        user = await UserService.get_user(tg_id=tg_id)

        # ________________________________________
        # Получаем активный кошелек (он приватный)
        active_wallet_private = await WalletService.get_active_wallet(tg_id=tg_id)
        # Ковертируем в публичный
        active_wallet_private_bytes = await SolanaService.convert_to_bytes(base58_private_key=active_wallet_private)
        active_wallet_public = await SolanaService.get_pubkey_from_private_key(secret_key_bytes=active_wallet_private_bytes)
        # ________________________________________
        async with AsyncSessionLocal() as session:
            wallets = await WalletRepository.get_all_user_wallets(
                session=session,
                user_id=user.id
            )
            wallets_and_balance = []

            tasks = []

        for wallet in wallets:
            secret_key_bytes = await SolanaService.convert_to_bytes(base58_private_key=wallet.private_full_key)
            tasks.append(SolanaService.get_balance(full_key_bytes=secret_key_bytes))
        balances = await asyncio.gather(*tasks, return_exceptions=True)

        for wallet, bal in zip(wallets, balances):
            if isinstance(bal, Exception):
                bal = None
            wallets_and_balance.append({
                "public_key": wallet.public_key,
                "balance": bal
            })
        return wallets_and_balance, active_wallet_public

    @staticmethod
    async def get_balance_active_wallet(tg_id):
        user = await UserService.get_user(tg_id=tg_id)
        active_wallet_private_bytes = await SolanaService.convert_to_bytes(base58_private_key=user.active_wallet)
        sol_balance = await SolanaService.get_balance(full_key_bytes=active_wallet_private_bytes)
        pubkey = await SolanaService.get_pubkey_from_private_key(secret_key_bytes=active_wallet_private_bytes)
        return sol_balance, pubkey


    @staticmethod
    async def get_all_wallet(tg_id):
        user = await UserService.get_user(tg_id=tg_id)
        async with AsyncSessionLocal() as session:
            wallets = await WalletRepository.get_all_user_wallets(
                session=session,
                user_id=user.id
            )

        return wallets

    @staticmethod
    async def update_new_active_wallet(tg_id, pubkey):
        user = await UserService.get_user(tg_id=tg_id)
        async with AsyncSessionLocal() as session:
            wallets = await WalletRepository.get_all_user_wallets(
                session=session,
                user_id=user.id
            )
        print(f"адрес, который ищем: {pubkey}")
        for wallet in wallets:
            if wallet.public_key == pubkey:
                await UserRepository.update_active_wallet(
                    session=session,
                    user_id=user.id,
                    active_wallet=wallet.private_full_key
                )




    @staticmethod
    async def get_active_wallet_public_address(tg_id):
        user = await UserService.get_user(tg_id=tg_id)
        active_wallet_private = user.active_wallet
        active_wallet_private_bytes = await SolanaService.convert_to_bytes(base58_private_key=active_wallet_private)
        active_wallet_pubkey = await SolanaService.get_pubkey_from_private_key(secret_key_bytes=active_wallet_private_bytes)
        return active_wallet_pubkey

    @staticmethod
    async def withdraw_sol(tg_id, withdraw_address, amount_sol):
        user = await UserService.get_user(tg_id=tg_id)

        active_wallet_private_bytes = await SolanaService.convert_to_bytes(base58_private_key=user.active_wallet)
        sol_balance = await SolanaService.get_balance(full_key_bytes=active_wallet_private_bytes)

        withdraw_address_pubkey = await SolanaService.convert_to_bytes(base58_private_key=withdraw_address)

        if sol_balance < amount_sol:
            raise ValueError("❌ Недостаточно средств\n"
                             "Введите другую сумму")

        tx = await SolanaService.send_sol(
            full_key_bytes=active_wallet_private_bytes,
            recipient_address=withdraw_address_pubkey,
            amount_sol=amount_sol
        )
        return tx













