import asyncio
import os
from datetime import datetime, timedelta, timezone

from telethon import TelegramClient
from telethon.errors import FloodWaitError
from telethon.sessions import StringSession
from telethon.tl.functions.account import UpdateProfileRequest

TZ = timezone(timedelta(hours=5))


async def main():
    client = TelegramClient(
        StringSession(os.environ["TG_SESSION"]),
        int(os.environ["TG_API_ID"]),
        os.environ["TG_API_HASH"],
    )
    await client.connect()
    if not await client.is_user_authorized():
        raise SystemExit("Sessiya yaroqsiz, qaytadan yarating")
    t = datetime.now(TZ).strftime("%H:%M")
    try:
        await client(UpdateProfileRequest(first_name=f"{t} 🌒⭐", about=t))
        print("Yangilandi:", t)
    except FloodWaitError as e:
        print("Cheklov, kutish kerak:", e.seconds)
    finally:
        await client.disconnect()


asyncio.run(main())
