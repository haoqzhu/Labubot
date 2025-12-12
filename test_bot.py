import asyncio
import json
from bot import notify_discord

with open("config.json", encoding="utf-8") as f:
    config = json.load(f)

webhook_url = config.get("discord_webhook")

async def test():
    await notify_discord(webhook_url, "🔔 **New Labubu Detected!**")

asyncio.run(test())