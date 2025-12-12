import asyncio
import json
from datetime import datetime
from scraper import scrape_labubu
from bot import notify_discord

with open("config.json", encoding="utf-8") as f:
    config = json.load(f)

proxy = config.get("proxy", None)
discord_webhook = config.get("discord_webhook")
active_hours = config.get("active_hours", list(range(24)))

async def run():
    await notify_discord(discord_webhook, "🤖 Labubu Bot is now online and monitoring")
    seen = set()
    while True:
        now = datetime.now().hour
        if now in active_hours:
            # await notify_discord(discord_webhook, f"✅ Check started at {now}:00")
            try:
                products = await scrape_labubu(proxy)
                if products:
                    from scraper import add_to_cart
                    for item in products:
                        if item['title'] in seen:
                            continue
                        seen.add(item['title'])
                        msg = f"🔔 **New Labubu Detected!**\n{item["title"]}\n{item["url"]}"
                        await notify_discord(discord_webhook, msg)
                        success = await add_to_cart(item['url'])
                        if success:
                            await notify_discord(discord_webhook, f"✅ Successfully added to cart: {item['title']}")
                        else:
                            await notify_discord(discord_webhook, f"⚠️ Failed to add to cart: {item['title']}")
                # else:
                #     await notify_discord(discord_webhook, "❌ No new Labubu products found this check.")
            except Exception as e:
                await notify_discord(discord_webhook, f"❗️ Error: {e}")
        # else:
        #     await notify_discord(discord_webhook, f"{now}:00 -- Time outside active_hours. Bot paused.")
                
        await asyncio.sleep(60)  # Check every minute

if __name__ == "__main__":
    asyncio.run(run())