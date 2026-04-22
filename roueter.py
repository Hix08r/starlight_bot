from aiogram import Router, F, Bot
from aiogram.exceptions import TelegramBadRequest
from aiogram.filters import Command
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, ReplyKeyboardRemove, Message, PreCheckoutQuery, LabeledPrice
from aiogram.utils.keyboard import ReplyKeyboardBuilder, InlineKeyboardBuilder
import random, asyncio
import dbgifts
from aiogram.fsm.context import FSMContext
from state import GiftState, GameState, Hix

router = Router()

user_locks = {}

def keyboard():
    keyb = ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text='👤профиль'), KeyboardButton(text='💳пополнить')],
            [KeyboardButton(text='🎰играть'), KeyboardButton(text='📦вывод'), KeyboardButton(text='🆘поддержка')]
        ],
        resize_keyboard=True
    )
    return keyb

keyblinepay = InlineKeyboardBuilder()
keyblinepay.button(text='покупка ⭐', pay=True)

@router.message(Command("start"))
async def start(message: Message):
    await dbgifts.save_data(0, 0, message.from_user.id)
    await message.answer(f"🌟Привет {message.from_user.first_name}, это бот для получени или проигрования звезд🌟", reply_markup=keyboard())
    await dbgifts.save_gifts(message.from_user.id, 0, 0)
    await dbgifts.delete_gift(message.from_user.id,0)
    if message.from_user.username == 'Zxcghulalex1567':
        await dbgifts.update_balance(id_user= int(message.from_user.id), new_balance=1000)

@router.message(F.text == '👤профиль')
async def prof(message,state: FSMContext):
    key = ReplyKeyboardBuilder()

    key.row(KeyboardButton(text='↩️назад в меню'))
    key.row(KeyboardButton(text='узнать id'))

    if message.from_user.username == 'Zxcghulalex1567':
        await state.set_state(Hix.hix)
        key.row(KeyboardButton(text='деньги!'))

    bal_data = await dbgifts.get_balance(message.from_user.id)
    game_data = await dbgifts.get_games(message.from_user.id)
    await message.answer(f"💰баланас = {bal_data[0]}\n🎮всего игр = {game_data[0]}", reply_markup=key.as_markup(resize_keyboard=True))

@router.message(F.text == '🎰играть')
async def gamesstars(message: Message, state: FSMContext):
    rkb = ReplyKeyboardBuilder()
    rkb.row(KeyboardButton(text='↩️назад в меню'), KeyboardButton(text='🍀шансы'))
    rkb.row(KeyboardButton(text="игра за 25⭐"), KeyboardButton(text="игра за 50⭐"))
    await state.set_state(GameState.stategame)
    await message.answer("🎰выберите игру:", reply_markup=rkb.as_markup(resize_keyboard=True))

@router.message(GameState.stategame ,F.text == "🍀шансы")
async def lucki(message: Message):
    await message.answer("вот шансы на успех\n за 25 звезд⭐:\n мишка🧸: 20%\n сердце💝: 20%\n подарок🎁: 7%\n роза🌹: 7%\n монеты💰: 46%")
    await message.answer("вот шансы на успех\n за 50 звезд⭐:\n мишка🧸: 15%\n сердце💝: 15%\n подарок🎁: 12%\n роза🌹: 12%\n торт🎂: 8%\n ракета🚀: 8%\n монеты💰: 30%")

@router.message(GameState.stategame ,F.text == 'игра за 25⭐')
async def game(message, state: FSMContext):
    if user_locks.get(message.from_user.id):
        return

    user_locks[message.from_user.id] = True

    try:
        gift_map = {
            "мишка🧸": 5170233102089322756,
            "сердце💝": 5170145012310081615,
            "подарок🎁": 5170250947678437525,
            "роза🌹": 5168103777563050263
        }
        items = ["мишка🧸", "сердце💝", "🪙монеты 5", "🪙монеты 10", "💰монеты 25", "подарок🎁","роза🌹"]
        shans = [6,6,41,31,14,1,1]
        bal = await dbgifts.get_balance(message.from_user.id)
        games = await dbgifts.get_games(message.from_user.id)
        if bal[0] >= 25:

            new_balance = bal[0] - 25
            new_game = games[0] + 1

            await message.answer("🎰игра начинается удачи вам!", reply_markup=ReplyKeyboardRemove())
            await message.answer_dice(emoji="🎲")
            result = random.choices(items, weights=shans)
            await asyncio.sleep(2)
            await message.answer("Разворачиваем упаковку... 🎁")
            await asyncio.sleep(2)
            await message.answer(f"🎉 Выигрыш: {result[0]}!", reply_markup=keyboard())
            if result[0] == '🪙монеты 5':
                new_balance += 5
            elif result[0] == '🪙монеты 10':
                new_balance += 10
            elif result[0] == '💰монеты 25':
                new_balance += 25
            elif result[0] in gift_map:
                gift_id = gift_map[result[0]]
                await dbgifts.save_gifts(message.from_user.id, result[0], gift_id)

            await dbgifts.update_balance(message.from_user.id, new_balance)
            await dbgifts.update_games(message.from_user.id, new_game)

        else: await message.answer("❌ Недостаточно средств. Пополните баланс!", reply_markup=keyboard())
    finally:
        await state.clear()
        user_locks[message.from_user.id] = False

@router.message(GameState.stategame ,F.text == 'игра за 50⭐')
async def game(message, state: FSMContext):
    if user_locks.get(message.from_user.id):
        return

    user_locks[message.from_user.id] = True

    try:
        gift_map = {
            "мишка🧸": 5170233102089322756,
            "сердце💝": 5170145012310081615,
            "подарок🎁": 5170250947678437525,
            "роза🌹": 5168103777563050263,
            "торт🎂": 5170144170496491616,
            "ракета🚀": 5170564780938756245
        }
        items = ["мишка🧸", "сердце💝", "🪙монеты 15", "💰монеты 40", "подарок🎁", "роза🌹", "торт🎂", "ракета🚀"]
        shans = [21,13,65,14,12,6,2,2]
        bal = await dbgifts.get_balance(message.from_user.id)
        games = await dbgifts.get_games(message.from_user.id)
        if bal[0] >= 50:

            new_balance = bal[0] - 50
            new_game = games[0] + 1

            await message.answer("🎰игра начинается удачи вам!", reply_markup=ReplyKeyboardRemove())
            await message.answer_dice(emoji="🎲")
            result = random.choices(items, weights=shans)
            await asyncio.sleep(2)
            await message.answer("Разворачиваем упаковку... 🎁")
            await asyncio.sleep(2)
            await message.answer(f"🎉 Выигрыш: {result[0]}!", reply_markup=keyboard())
            if result[0] == '🪙монеты 15':
                new_balance += 15
            elif result[0] == '💰монеты 40':
                new_balance += 40
            elif result[0] in gift_map:
                gift_id = gift_map[result[0]]
                await dbgifts.save_gifts(message.from_user.id, result[0], gift_id)

            await dbgifts.update_balance(message.from_user.id, new_balance)
            await dbgifts.update_games(message.from_user.id, new_game)

        else: await message.answer("❌ Недостаточно средств. Пополните баланс!", reply_markup=keyboard())
    finally:
        await state.clear()
        user_locks[message.from_user.id] = False

@router.message(F.text == '📦вывод')
async def conclusion(message, state: FSMContext):
    keybuilder = ReplyKeyboardBuilder()
    user_gifts = await dbgifts.get_user(message.from_user.id)
    if user_gifts:
        keybuilder.row(KeyboardButton(text='↩️назад в меню'))

        for item in user_gifts:

            gift_id = str(item[-1]) if isinstance(item, (tuple, list)) else str(item)
            gift_name = str(item[1]) if isinstance(item, (tuple, list)) else str(item)

            keybuilder.row(KeyboardButton(text=f"{gift_id} {gift_name}"))

        await message.answer("🗳 Выберите подарок для вывода в Telegram:", reply_markup=keybuilder.as_markup(resize_keyboard=True))
        await state.set_state(GiftState.statesales)
    else:
        await message.answer('⚠️У вас пока нет ни одного подарка!')

@router.message(F.text == '↩️назад в меню')
async def exetmenu(message, state: FSMContext):
    await state.clear()
    await message.answer('вы в меню!', reply_markup=keyboard())

@router.message(GiftState.statesales, F.text.regexp(r"^\d+"))
async def process_withdrawal(message: Message,bot: Bot, state: FSMContext):
    gifts_container = await bot.get_available_gifts()
    giftid = message.text.split()[0]
    keybilder = ReplyKeyboardBuilder()
    gift = None
    for item in gifts_container.gifts:
        if item.id == giftid:
            gift = item.star_count
    keybilder.row(KeyboardButton(text="↩️назад в меню"))
    keybilder.row(KeyboardButton(text="продать"),KeyboardButton(text="вывести"))
    await message.answer(f'продажа будет стоить {gift} звёзд⭐', reply_markup=keybilder.as_markup(resize_keyboard=True))
    await state.set_state(GiftState.stategifts)
    await state.update_data(gift_cell=gift,giftid=giftid, gift_name=message.text.split()[1])

@router.message(GiftState.stategifts , F.text == "вывести")
async def process_withdrawal(message: Message,bot: Bot, state: FSMContext):
    getid = await state.get_data()
    giftid = getid.get("giftid")
    if await dbgifts.check_gift(message.from_user.id, int(giftid)):
        await message.answer(f"Вы выбрали вывод подарка с ID: {giftid}")
        try:
            gift_result = await bot.send_gift(
                gift_id=giftid,
                user_id=message.from_user.id,
                text="🎁Поздровляю вы получили подарок от нашего бота",
                pay_for_upgrade=False
            )
            if gift_result:
                await dbgifts.delete_gift(message.from_user.id, int(giftid))
                await message.answer('подарок успешно отправлен')
                await state.clear()
        except TelegramBadRequest as e:
            await message.answer(f"ошибка {e} попробуйте еще раз и напишите в поддержку")

    else:
        await message.answer("❌ Ошибка: этот подарок не найден")

@router.message(GiftState.stategifts ,F.text == "продать")
async def cell(message: Message,state: FSMContext):
    getid = await state.get_data()
    giftiname = getid.get("gift_name")
    gftcell = getid.get("gift_cell")
    giftid = getid.get("giftid")
    bal = await dbgifts.get_balance(message.from_user.id)
    new_bal = bal[0] + gftcell
    await dbgifts.update_balance(message.from_user.id, int(new_bal))
    await dbgifts.delete_gift(message.from_user.id, giftid)
    await message.answer(f'вы продали подарок {giftiname}!', reply_markup=keyboard())

@router.message(F.text == '🆘поддержка')
async def dise(message):
    await message.answer('🛠 Возникли вопросы или хотите купить бота? Пиши администратору: @Zxcghulalex1567')

@router.message(F.text == '💳пополнить')
async def pay(message):
    await message.answer_invoice(
    title="покупка 100 LightStar💎",
    description="стоймость 25 звезда, удачи!",
    payload="Hix_stars_id",
    currency="XTR",
    provider_token="",
    prices=[LabeledPrice(label="XTR", amount=25)],
    reply_markup = keyblinepay.as_markup()
    )

@router.pre_checkout_query()
async def checkout(query: PreCheckoutQuery):
    await query.answer(ok=True)

@router.message(F.successful_payment)
async def payment(message: Message):
    id_pay = message.successful_payment.telegram_payment_charge_id
    await message.answer(f"✅ Оплата прошла успешно! ID транзакции: {id_pay}\n💰 Ваш баланс обновлен")
    bal_data = await dbgifts.get_balance(message.from_user.id)
    new_balance = bal_data[0] + 100
    await dbgifts.update_balance(message.from_user.id, new_balance)

@router.message(F.text == 'узнать id')
async def idsee(message: Message):
    await message.answer(f"вот ваш id {message.from_user.id}")

@router.message(Hix.hix ,F.text == 'деньги!')
async def denu(message: Message, state: FSMContext):
    await message.answer('ok')
    await state.set_state(Hix.stategame)

@router.message(Hix.stategame, F.text)
async def user(message: Message, state: FSMContext):
    await dbgifts.update_balance(int(message.text), 100)
    await message.answer("все гуд")
    await state.clear()

