import os
from aiogram import Bot, Dispatcher, types
from aiogram.filters import CommandStart
from aiogram.webhook.aiohttp_server import SimpleRequestHandler, setup_application
from aiohttp import web

TOKEN = os.environ["BOT_TOKEN"]
WEBHOOK_URL = os.environ.get("WEBHOOK_URL", "").strip()
WEBHOOK_PATH = "/webhook"

dp = Dispatcher()


@dp.message(CommandStart())
async def on_start(message: types.Message):
    await message.answer(
        "Assalomu alaykum! Bot ishlayapti. Business (Kotib) rejimiga ulab sinab ko‘ring."
    )


@dp.business_connection()
async def on_business_connection(conn: types.BusinessConnection):
    print(f"Business connection: id={conn.id}, enabled={conn.is_enabled}")


@dp.business_message()
async def on_business_message(message: types.Message):
    if message.from_user and message.from_user.is_bot:
        return
    await message.answer(
        "Assalomu alaykum. Hozir bandman — xabaringizni qoldiring, bo‘shashim bilan javob beraman."
    )


async def on_startup(bot: Bot):
    if WEBHOOK_URL:
        await bot.set_webhook(WEBHOOK_URL)


def main():
    bot = Bot(token=TOKEN)
    dp.startup.register(on_startup)

    app = web.Application()
    SimpleRequestHandler(dispatcher=dp, bot=bot).register(app, path=WEBHOOK_PATH)
    setup_application(app, dp, bot=bot)

    port = int(os.environ.get("PORT", 8080))
    web.run_app(app, host="0.0.0.0", port=port)


if __name__ == "__main__":
    main()
