import asyncio
from solana.keypair import Keypair
from solana.rpc.api import Client
from solana.system_program import TransferParams, transfer
from solana.transaction import Transaction
from solana.publickey import PublicKey
from solana.rpc.types import TxOpts

LAMPORTS = 1_000_000_000
client = Client("https://api.devnet.solana.com")

class SolanaService:

    @staticmethod
    # Генерация нового кошелька
    async def generate_wallet():
        wallet = Keypair.generate()
        full_key = wallet.secret_key  # 64 байта

        # wallet.public_key - Публичный ключ
        # full_key - Приватный ключ
        return str(wallet.public_key), full_key.hex()

    @staticmethod
    # Получение баланс по паблик ключу
    async def get_balance(full_key_bytes):
        wallet = Keypair.from_secret_key(full_key_bytes)
        pubkey = PublicKey(str(wallet.public_key))  # solana-py PublicKey
        res = client.get_balance(pubkey)
        sol_balance = res.value / LAMPORTS
        return sol_balance

# # Получение баланса
# async def get_balance(full_key_bytes):
#     wallet = Keypair.from_secret_key(full_key_bytes)
#     pubkey = PublicKey(str(wallet.public_key))  # solana-py PublicKey
#     res = client.get_balance(pubkey)
#     print(f"Balance for {pubkey}: {res.value / LAMPORTS} SOL")
#
#
#
# # Аирдроп на Devnet
# async def request_airdrop(full_key_bytes, sol_amount=1):
#     wallet = Keypair.from_secret_key(full_key_bytes)
#     pubkey = PublicKey(str(wallet.public_key))
#     lamports = int(sol_amount * LAMPORTS)
#     tx = client.request_airdrop(pubkey, lamports)
#     client.confirm_transaction(tx)
#     print(f"Airdrop of {sol_amount} SOL done: {pubkey}")
#
#
# # Отправка SOL
# async def send_sol(full_key_bytes, recipient_address, amount_sol):
#     wallet = Keypair.from_secret_key(full_key_bytes)
#     sender_pubkey = PublicKey(wallet.public_key)
#     recipient_pubkey = PublicKey(recipient_address)
#     lamports = int(amount_sol * LAMPORTS)
#
#     txn = Transaction()
#     txn.add(
#         transfer(
#             TransferParams(
#                 from_pubkey=sender_pubkey,
#                 to_pubkey=recipient_pubkey,
#                 lamports=lamports
#             )
#         )
#     )
#
#     # Отправка транзакции
#     tx_resp = client.send_transaction(txn, wallet, opts=TxOpts(skip_preflight=False))
#     signature_obj = tx_resp.value
#     print(f"Transaction signature {signature_obj}")
#
#
#
#
# if __name__ == "__main__":
#     full_key_bytes = b'\xf6CE\xd25\xfb`\xc4\xdc/\x04\xe7D7\xac\x19+0\x90\x8c\xee\x10\x90\x86\xa7F\x96tX\x0b\x95\xfd7dG\x02\xe8\xb2\xb8\xbf\xaeZ{pn$v%\xe1\xe5\x9a\x8c\xfb\xd4\xe5\xb8$n\n\xe9\x18\x94 \x95'

    # # Генерация нового кошелька
    # wallet, full_key_bytes = generate_wallet()
    #
    # # Запрос аирдропа 1 SOL
    # request_airdrop(full_key_bytes, 1)

    # full_key_bytes = b'\xf6CE\xd25\xfb`\xc4\xdc/\x04\xe7D7\xac\x19+0\x90\x8c\xee\x10\x90\x86\xa7F\x96tX\x0b\x95\xfd7dG\x02\xe8\xb2\xb8\xbf\xaeZ{pn$v%\xe1\xe5\x9a\x8c\xfb\xd4\xe5\xb8$n\n\xe9\x18\x94 \x95'
    # # Проверка баланса
    # get_balance(full_key_bytes)
    #
    # # Отправка 0.1 SOL другому адресу
    # recipient = "CSL3SGdpLf9ShW8jnmKNFegYsXKiECxbag7DqmBJVR9R"
    # send_sol(full_key_bytes, recipient, 0.1)
    # #
    # # Проверка баланса снова
    # get_balance(full_key_bytes)