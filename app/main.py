from aiogram import Bot, Dispatcher, Router, F
from aiogram.filters import Command, CommandStart
from aiogram.types import Message, CallbackQuery
from app import keybards as df
import aiosqlite
import asyncio
import sqlite3
from aiogram.fsm.state import StatesGroup, State
from aiogram.fsm.context import FSMContext


TOKEN = '8217219089:AAHp-G74xqSJ2XFwUhnPTVPkk0oDF0FZEr8'

bot = Bot(token=TOKEN)
dp = Dispatcher()
router = Router()
Channel = '@infoarcss'


class ReplenishStates(StatesGroup):
    waiting_for_amount = State()


DB_PATH = "fdatabase.db"

async def init_db():
    async with aiosqlite.connect(DB_PATH) as db:
        await db.execute("""
            CREATE TABLE IF NOT EXISTS users (
                user_id INTEGER PRIMARY KEY,
                balance REAL DEFAULT 0
            )
        """)
        await db.execute("""
            CREATE TABLE IF NOT EXISTS purchases (
                purchase_id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL,
                product_name TEXT NOT NULL,
                amount REAL NOT NULL,
                purchase_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (user_id) REFERENCES users(user_id)
            )
        """)
        await db.commit()



async def get_user_balance_and_purchases(user_id: int):
    async with aiosqlite.connect(DB_PATH) as db:
        # Получаем баланс
        cursor = await db.execute("SELECT balance FROM users WHERE user_id = ?", (user_id,))
        row = await cursor.fetchone()
        balance = row[0] if row else 0

        # Считаем количество покупок
        cursor = await db.execute("SELECT COUNT(*) FROM purchases WHERE user_id = ?", (user_id,))
        row = await cursor.fetchone()
        purchases_count = row[0] if row else 0

    return balance, purchases_count


@router.message(CommandStart())
async def start(message: Message):
    photo_main = ('AgACAgIAAxkBAANFaIx4FlnEwKU72-kTyU-16DKRWRcAAjD6M'
                  'RtnCGFIq8wNiuvy3eIBAAMCAAN4AAM2BA')
    await message.answer_photo(photo=photo_main,caption=
        f'Добро пожаловать в <b>Anonim Shop</b>!\n\n'
        f'<b>Anonim Shop</b> - это лучший инфобот для воркеров СНГ!\n'
        f'Почему так?\n'
        f'Мы предлагаем <b>БЕСПЛАТНЫЕ</b> товары, такие  как:\n'
        f'<pre>Мануалы\nГолосовые паки\nПаки моделей\nЧаты для ворка</pre>\n\n'
        f'<i>Несколько лет нахождения в разных тимах дал нам много опыта</i>,\n'
        f'<i>поэтому мы предоставляем вам так же платный услуги, по низким ценам!</i>',
        parse_mode='HTML', reply_markup=df.main
    )


@router.message(F.text == '📁 Личный кабинет')
async def person(message: Message):
    user_id = message.from_user.id
    balance, purchases_count = await get_user_balance_and_purchases(user_id)
    photo_PROFILE = ('AgACAgIAAxkBAANGaIx4Fhb_7Ty7FrTS-mtEDnF'
                     'Qz_gAAjH6MRtnCGFIpDmqR9FEFNABAAMCAAN4AAM2BA')
    await message.answer_photo(photo=photo_PROFILE, caption=f'Добро пожаловать в профиль, '
                                                            f'<b>{message.from_user.first_name}!</b>\n\n'
                                                            f'ID: <b>{message.from_user.id}</b>\n'
                                                            f'<i>💵 Твой баланс:</i> <b>{balance}</b>\n'
                                                            f'<i>📝 Количество покупок:</i>'
                                                            f'<b>{purchases_count}</b>',
                               parse_mode='HTML', reply_markup=df.profile)

@router.message(F.text == 'ℹ️ Инфо')
async def info(message: Message):
    photo_main = ('AgACAgIAAxkBAANFaIx4FlnEwKU72-kTyU-16DKRWRcAAjD6M'
                  'RtnCGFIq8wNiuvy3eIBAAMCAAN4AAM2BA')
    await message.answer_photo(photo=photo_main,
        caption=(
            "🛒 **Добро пожаловать в ANONIM shop!**\n\n"
            "ANONIM shop — это современный магазин цифровых товаров, "
            "где анонимность и безопасность стоят на первом месте.\n\n"
            "🔹 Широкий ассортимент качественных цифровых продуктов:\n"
            "   - виртуальные номера и аккаунты\n"
            "   - эксклюзивные мануалы и полезные инструменты\n\n"
            "🔹 Надежные решения для работы и развлечений в сети\n"
            "🔹 Удобная оплата и поддержка\n\n"
            "Ваши данные под надежной защитой — выбирайте ANONIM shop для "
            "комфортного и безопасного цифрового шопинга!"
        ),
        parse_mode='Markdown', reply_markup=df.info
    )


@router.message(F.text == '🌐 Тех. поддержка')
async def support(message: Message):
    await message.answer(
        text=(
            "Здравствуйте! 👋\n\n"
            "Если у вас возникли вопросы или проблемы, наша команда технической поддержки всегда готова помочь вам.\n\n"
            "Пожалуйста, опишите вашу ситуацию максимально подробно — это поможет нам быстрее решить ваш вопрос.\n\n"
            "Вы можете написать сюда или связаться с нами по электронной почте: "
            "[support@anonimshop.example](mailto:support@anonimshop.example)\n\n"
            "Спасибо, что выбрали ANONIM shop! 🙌"
        ),
        parse_mode='Markdown', reply_markup=df.support
    )



@router.callback_query(F.data == 'replenish')
async def replenish(callback: CallbackQuery):
    await callback.answer()
    await callback.message.answer(f'Выберите способ пополнения:',
                                  reply_markup=df.replenish)


@router.callback_query(F.data == 'bank_card')
async def bank_card(callback: CallbackQuery, state: FSMContext):
    await callback.answer()
    await callback.message.edit_text(text=f'<b>Введите сумму пополнения:</b>', parse_mode='HTML')
    await state.set_state(ReplenishStates.waiting_for_amount)

# Обработчик ввода суммы
@router.message(ReplenishStates.waiting_for_amount)
async def process_amount(message: Message, state: FSMContext):
    amount_text = message.text.strip()
    try:
        amount = float(amount_text)
        if amount <= 0:
            await message.answer("Пожалуйста, введите положительное число.")
            return
    except ValueError:
        await message.answer("Пожалуйста, введите корректное число.")
        return

    await state.update_data(amount=amount)

    await message.answer(f"Вы ввели сумму: <b>{amount:.2f}</b>.\n\n"
                         f"[🇷🇺]Реквизиты для оплаты: 938482939282883\n"
                         f"Банк: Т-Банк\n\n"
                         f"❗️<b>ВНИМАНИЕ</b>: <i>После оплаты отправьте чек в тех. поддержку</i>",
                         parse_mode='HTML', reply_markup=df.support)

    await state.clear()


@router.message(F.text == '🃏 Товары и услуги')
async def goods(message: Message):
    await message.answer(f'Ты решил идти в плотный ворк?\n'
                         f'Сначала посмотри мануалы лидеров!\n'
                         f'Выбери категорию товара:', reply_markup=df.goods)


@router.callback_query(F.data == 'voice')
async def voice(callback: CallbackQuery):
    await callback.answer()
    await callback.message.edit_text(text=f'Категория: <b>Голосовые сообщения</b>',
                                     parse_mode='HTML', reply_markup=df.voice)

@router.callback_query(F.data == 'man')
async def man(callback: CallbackQuery):
    await callback.answer()
    urll = 'https://t.me/gsmysdg'
    await callback.message.edit_text(text=f'Канал с мужскими голосовыми:\n\n'
                                          , reply_markup=df.man)

@router.callback_query(F.data == 'backe')
async def backe(callback: CallbackQuery):
    await callback.answer()
    await callback.message.edit_text(text=f'Ты решил идти в плотный ворк?\n'
                         f'Сначала посмотри мануалы лидеров!\n'
                         f'Выбери категорию товара:', reply_markup=df.goods)

@router.callback_query(F.data == 'woman')
async def woman(callback: CallbackQuery):
    await callback.answer()
    await callback.message.edit_text(text='Каналы с голосовыми:',
                                     reply_markup=df.woman)


@router.callback_query(F.data == 'manuals')
async def manuals(callback: CallbackQuery):
    await callback.answer()
    await callback.message.edit_text(text=f'Категория: <b>МАНУАЛЫ</b>',
                                     parse_mode='HTML', reply_markup=df.manuals)

@router.callback_query(F.data == 'nft')
async def nft(callback: CallbackQuery):
    await callback.answer()
    await callback.message.edit_text(text=f'<b>НФТ</b> - отличный выбор!\n'
                                          f'Одна из самых крутых ск#м-тематик, здесь'
                                          f' ты сможешь делать большие иксы!',
                                     reply_markup=df.nft, parse_mode='HTML')

@router.callback_query(F.data == 'traid')
async def traid(callback: CallbackQuery):
    await callback.answer()
    await callback.message.edit_text(text=f'<b>Трейд</b> - хорошая тематика, в ней можно делать '
                                          f'огромные иксы.\n'
                                          f'Но сейчас мало кто верит в крипту, '
                                          f'поэтому нужен хороший прогрев',
                                     parse_mode='HTML', reply_markup=df.traid)

@router.callback_query(F.data == 'escort')
async def escort(callback: CallbackQuery):
    await callback.answer()
    await callback.message.edit_text(text=f'<b>Эскорт</b> - никогда не вымирающая тема.\n'
                                          f'Тысячи одиноких мужчин готовы платить разгульным девушкам!\n'
                                          f'<b>Совет</b>: <i>лейте больше трафика, пропуская</i>'
                                          f' <i>халявщиков или тех,</i>'
                                          f'<i>кто оплатит при встрече!</i>',
                                     parse_mode='HTML', reply_markup=df.escort)

@router.callback_query(F.data == 'moms')
async def moms(callback: CallbackQuery):
    await callback.answer()
    await callback.message.edit_text(text='<b>Мамки</b> - легкоразводимые люди, '
                                          'но обычно у них меньше денег,'
                                          'чем у мужиков!', parse_mode='HTML',
                                     reply_markup=df.moms)

@router.callback_query(F.data == 'mreo')
async def mreo(callback: CallbackQuery):
    await callback.answer()
    await callback.message.edit_text(text=f'<b>МРЭО</b> - отличная тематика, но нужны расходы.\n'
                                          f'Профиты могут быть огромными, если хорошо вложиться!',
                                     parse_mode='HTML', reply_markup=df.mreo)



@router.callback_query(F.data == 'back')
async def back(callback: CallbackQuery):
    await callback.answer()
    await callback.message.edit_text(text=f'Категория: <b>МАНУАЛЫ</b>',
                                     parse_mode='HTML', reply_markup=df.manuals)


@router.callback_query(F.data == 'work_mreo')
async def work_mreo(callback: CallbackQuery):
    await callback.answer()  # Отвечаем на callback, чтобы убрать "часики"
    await callback.message.answer('🪪')  # Отправляем эмодзи отдельно для акцента
    await callback.message.answer(
        text=(
            "🔹 **Заинтересовался изготовкой прав?**\n\n"
            "Тогда подавай заявку в мою тиму!\n\n"
            "✅ Лучшие мануалы\n"
            "✅ Отрисовки\n"
            "✅ Отзывы"
        ),
        parse_mode='Markdown', reply_markup=df.mreo_bot
    )


@router.callback_query(F.data == 'close')
async def close(callback: CallbackQuery):
    await callback.answer()
    await callback.message.edit_text(
        text=(
            "🔥 **УУУ, привет, воркер!** 🔥\n\n"
            "Ты решил *углубиться* в нашу сферу и делать **большие профиты**?\n"
            "Тогда тебе точно к нам!\n\n"
            "Оплата один раз — и ты получаешь доступ к таким материалам:\n"
            "📘 **Мануал по соц. инженерии**\n"
            "🧠 *Психология больших профитов*\n"
            "🔒 `Закрытые мануалы по NFT и трейдингу`\n\n"
            "_Не упусти свой шанс прокачать навыки и увеличить доход!_"
        ),
        parse_mode='Markdown', reply_markup=df.close
    )

@router.callback_query(F.data == 'models')
async def models(callback: CallbackQuery):
    await callback.answer()
    await callback.message.edit_text(text=f'Категория: <b>МОДЕЛИ</b>',
                                     parse_mode='HTML', reply_markup=df.models)

@router.callback_query(F.data == 'numbers')
async def numbers(callback: CallbackQuery):
    await callback.answer()
    await callback.message.edit_text(
        text=(
            "📢 **Дорогой воркер!**\n\n"
            "В данный момент наш магазин предоставляет номера только для стран СНГ.\n"
            "В скором времени мы расширим каталог товаров.\n\n"
            "💳 *Цены на номера:*\n"
            "🇷🇺 Русский номер — **300 руб**\n"
            "🇺🇦 Украинский номер — **350 руб**\n"
            "🇧🇾 Белорусский номер — **300 руб**\n"
            "🇹🇯 Таджикский номер — **300 руб**\n"
            "🇺🇿 Узбекский номер — **300 руб**"
        ),
        parse_mode='Markdown', reply_markup=df.numbers
    )


@router.message(F.photo)
async def handle_photo(message: Message):
    photo_data = message.photo[-1]

    await message.answer(f'{photo_data}')


dp.include_router(router)

async def main():
    await init_db()
    await dp.start_polling(bot)

if __name__ == '__main__':
    asyncio.run(main())