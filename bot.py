import aiohttp
import json

async def notify_discord(webhook_url, message):
    async with aiohttp.ClientSession() as session:
        await session.post(webhook_url, json={"content": message})