from aiogram.fsm.state import State, StatesGroup

class ImportWalletState(StatesGroup):
    private_key = State()