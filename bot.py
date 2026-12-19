import asyncio
import json
import os
from aiogram import Bot, Dispatcher, F, types
from aiogram.filters import CommandStart
from aiogram.types import (
    KeyboardButton,
    ReplyKeyboardMarkup,
    WebAppInfo,
)

# Replace with your token from @BotFather (or set BOT_TOKEN env variable)
BOT_TOKEN = os.getenv("BOT_TOKEN", "YOUR_TELEGRAM_BOT_TOKEN")
# Public HTTPS URL where your Mini App is hosted on Netlify
WEBAPP_URL = os.getenv("WEBAPP_URL", "https://novastore077.netlify.app")

bot = 9189742309:AAE0eczD-BM7ajODeApC3KGl1v3o-sD6rK8
dp = Dispatcher()


@dp.message(CommandStart())
async def cmd_start(message: types.Message):
    """Send welcome message with a button that opens the Nova Store Mini App."""
    keyboard = ReplyKeyboardMarkup(
        keyboard=[
            [
                KeyboardButton(
                    text="🛍 Open Nova Store",
                    web_app=WebAppInfo(url=WEBAPP_URL),
                )
            ]
        ],
        resize_keyboard=True,
    )
    await message.answer(
        "👋 Welcome to <b>Nova Store</b>!\n"
        "Tap the button below to browse original training sneakers, "
        "check size conversions, and place your order.",
        reply_markup=keyboard,
        parse_mode="HTML",
    )


@dp.message(F.web_app_data)
async def handle_web_app_data(message: types.Message):
    """Receive order JSON sent by tg.sendData() from index.html."""
    try:
        data = json.loads(message.web_app_data.data)
        if data.get("action") == "new_order":
            reply = (
                f"✅ <b>New Order Received!</b>\n\n"
                f"🆔 Order: <b>{data.get('order_id')}</b>\n"
                f"💰 Total: <b>{data.get('total')}</b>\n"
                f"💳 Payment: {data.get('payment')}\n"
                f"🚚 Delivery: {data.get('delivery')}\n"
                f"📞 Phone: <b>{data.get('phone')}</b>\n\n"
                f"Our Tashkent courier will contact you shortly!"
            )
            await message.answer(reply, parse_mode="HTML")
        else:
            await message.answer(f"Received data: {data}")
    except Exception as e:
        await message.answer(f"Could not parse order data: {e}")


async def main():
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
