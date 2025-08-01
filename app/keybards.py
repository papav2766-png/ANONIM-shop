from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton, ReplyKeyboardMarkup, KeyboardButton
from aiogram.filters.callback_data import CallbackData

main = ReplyKeyboardMarkup(resize_keyboard=True, one_time_keyboard=True,
                           keyboard=[
                               [KeyboardButton(text='📁 Личный кабинет')],
                               [KeyboardButton(text='🃏 Товары и услуги')],
                               [KeyboardButton(text='ℹ️ Инфо'),
                                KeyboardButton(text='🌐 Тех. поддержка')]
                           ])

info = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='❕Инфоканал', url='https://t.me/infoarcss')],
    [InlineKeyboardButton(text='ВОРК МРЭО', callback_data='work_mreo')]
])

goods = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='Мануалы', callback_data='manuals')],
    [InlineKeyboardButton(text='Голосовые паки', callback_data='voice')],
    [InlineKeyboardButton(text='Модели', callback_data='models'),
     InlineKeyboardButton(text='Номера', callback_data='numbers')]
])

manuals = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='🌌 НФТ', callback_data='nft'),
     InlineKeyboardButton(text='💹 Трейд', callback_data='traid')],
    [InlineKeyboardButton(text='💝 Эскорт', callback_data='escort'),
     InlineKeyboardButton(text='🕊 Мамки', callback_data='moms')],
    [InlineKeyboardButton(text='🔐 Закрытые мануалы', callback_data='close')],
    [InlineKeyboardButton(text='🪪 МРЭО', callback_data='work_mreo')]
])


profile = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='📥 Пополнить', callback_data='replenish')],
    [InlineKeyboardButton(text='Реф. система', callback_data='referrals')]
])


nft = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='Мануал#1', url='https://telegra.ph/Vork-po-chatam-03-10'),
     InlineKeyboardButton(text='Мануал#2', url='https://telegra.ph/Manual-po-vorku-NFT-01-07')],
    [InlineKeyboardButton(text='Мануал#3', url='https://telegra.ph/Manual-05-16-10'),
     InlineKeyboardButton(text='Мануал#4', callback_data='man4')],
    [InlineKeyboardButton(text='🔙 Назад', callback_data='back')]
])

traid = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='Мануал#1', url='https://telegra.ph/Manual-dlya-raboty-10-trejd-12-14'),
     InlineKeyboardButton(text='Мануал#2', url='https://telegra.ph/Manual-po-napravleniyu'
                                               '-Trejding-ot-RGT-Team-05-29-2')],
    [InlineKeyboardButton(text='Мануал#3', url='https://telegra.ph/Manual-po-trejdingu-03-23'),
     InlineKeyboardButton(text='Мануал#4', url='https://teletype.in/@gteam/7iazReXhUva')],
[InlineKeyboardButton(text='🔙 Назад', callback_data='back')]
])


escort = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='Мануал#1', url='https://telegra.ph/ESCORT---osnovnaya-informaciya-06-07'),
     InlineKeyboardButton(text='Мануал#2', url='https://teletype.in/@gteam/Lacr_lcxvQn')],
    [InlineKeyboardButton(text='Мануал#3', callback_data='man3'),
     InlineKeyboardButton(text='Мануал#4', callback_data='man4')],
    [InlineKeyboardButton(text='🛍 Материалы', url='https://t.me/escortmateri')],
[InlineKeyboardButton(text='🔙 Назад', callback_data='back')]
])


moms = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='Мануал', url='https://t.me/mamkiwork')],
[InlineKeyboardButton(text='🔙 Назад', callback_data='back')]
])


mreo = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='Мануал', callback_data='mom_manual')],
[InlineKeyboardButton(text='🔙 Назад', callback_data='back')]
])


replenish = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='💳 Банковская карта', callback_data='bank_card')],
    [InlineKeyboardButton(text='💰 Быстрые платежи', callback_data='fast_payment')],
    [InlineKeyboardButton(text='🪙 Криптовалюта', callback_data='crypto')]
])

support = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='👨‍💻 Тех. поддержка', url='https://t.me/anonim_foundew')]
])

voice = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='Мужские', callback_data='man'),
     InlineKeyboardButton(text='Женские', callback_data='woman')]
])

man = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='Голосовые', url='https://t.me/gsmysdg')],
[InlineKeyboardButton(text='🔙 Назад', callback_data='backe')]
])

woman = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='Голосовые', url='https://t.me/gswomans')],
[InlineKeyboardButton(text='🔙 Назад', callback_data='backe')]
])

back = InlineKeyboardMarkup(inline_keyboard=
                            [[InlineKeyboardButton(text='🔙 Назад', callback_data='backe')]
])


close = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='😋 Купить доступ', url='https://t.me/anonim_foundew')],
[InlineKeyboardButton(text='🔙 Назад', callback_data='backe')]
])

models = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='Модели', url='https://t.me/pakmodels')],
[InlineKeyboardButton(text='🔙 Назад', callback_data='backe')]
])

numbers = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='Купить номер', url='https://t.me/anonim_foundew')],
[InlineKeyboardButton(text='🔙 Назад', callback_data='backe')]
])


mreo_bot = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text='Ворк бот', url='https://t.me/severaladmins_bot')]
])



