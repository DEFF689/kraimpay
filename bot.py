import os
import asyncio
from aiohttp import web
from aiogram import Bot, Dispatcher, F
from aiogram.filters import CommandStart
from aiogram.types import Message, CallbackQuery, InlineKeyboardMarkup, InlineKeyboardButton, WebAppInfo

TOKEN = "9282147629:AAEMDHuuuPo2evTCdBekB0X985AFqJfRqR4"
URL = "https://deff689.github.io/kraimpay/"

bot = Bot(token=TOKEN)
dp = Dispatcher()

@dp.message(CommandStart())
async def cmd_start(message: Message):
    kb = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="🌑 Открыть KRAIMPAY", web_app=WebAppInfo(url=URL))],
        [
            InlineKeyboardButton(text="📢 Канал", url="https://t.me/+nKKOzMBmI_Q5ZGUy"),
            InlineKeyboardButton(text="⭐ Отзывы", url="https://t.me/+wLQcYh03x9M0YTBi"),
            InlineKeyboardButton(text="🎧 Поддержка", url="https://t.me/skesww")
        ]
    ])
    await message.answer(
        f"🌑 <b>Добро пожаловать в KRAIMPAY, {message.from_user.first_name}!</b>\n\n"
        "💎 Быстрый обмен TON (РФ / СБП и РБ / М-банкинг)\n"
        "⭐ Покупка Telegram Stars от 50 шт. без комиссии\n\n"
        "👇 Нажми на кнопку ниже, чтобы открыть сервис:",
        reply_markup=kb,
        parse_mode="HTML"
    )

@dp.callback_query(F.data.startswith("approve_"))
async def process_approve(callback: CallbackQuery):
    parts = callback.data.split("_")
    user_id, order_id, stars = parts[1], parts[2], parts[3]
    try:
        await bot.send_message(
            chat_id=int(user_id),
            text=f"✅ <b>Заявка #{order_id} выполнена!</b>\n\n"
                 f"⭐ <b>{stars} Telegram Stars</b> успешно отправлены на указанный аккаунт.\n"
                 f"Спасибо, что выбираете <b>KRAIMPAY</b>! Будем рады вашему отзыву.",
            parse_mode="HTML"
        )
        await callback.message.edit_text(callback.message.text + "\n\n✅ <b>СТАТУС: ПОДТВЕРЖДЕНО И ВЫПОЛНЕНО</b>", parse_mode="HTML")
    except Exception as e:
        await callback.answer(f"Ошибка отправки: {e}", show_alert=True)

@dp.callback_query(F.data.startswith("reject_"))
async def process_reject(callback: CallbackQuery):
    parts = callback.data.split("_")
    user_id, order_id = parts[1], parts[2]
    try:
        await bot.send_message(
            chat_id=int(user_id),
            text=f"⏰ Заявка <b>#{order_id}</b> на покупку Stars отменена — оплата не поступила вовремя.\n\n"
                 f"Если вы уже отправили перевод, свяжитесь с поддержкой (@skesww).\n"
                 f"Иначе просто создайте новую заявку.",
            parse_mode="HTML"
        )
        await callback.message.edit_text(callback.message.text + "\n\n❌ <b>СТАТУС: ОТКЛОНЕНО (НЕ ОПЛАЧЕНО)</b>", parse_mode="HTML")
    except Exception as e:
        await callback.answer(f"Ошибка отправки: {e}", show_alert=True)

async def handle_ping(request):
    return web.Response(text="Bot is alive!")

async def main():
    app = web.Application()
    app.router.add_get('/', handle_ping)
    runner = web.AppRunner(app)
    await runner.setup()
    port = int(os.environ.get("PORT", 8080))
    site = web.TCPSite(runner, '0.0.0.0', port)
    await site.start()

    await bot.delete_webhook(drop_pending_updates=True)
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())

