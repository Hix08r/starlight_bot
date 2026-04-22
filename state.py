from aiogram.fsm.state import StatesGroup, State

class GiftState(StatesGroup):
    statesales = State()
    stategifts = State()

class GameState(StatesGroup):
    stategame = State()

class Hix(StatesGroup):
    hix = State()
    stategame = State()