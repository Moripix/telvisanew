import asyncio
import os
from dotenv import load_dotenv
from telethon import TelegramClient, events

load_dotenv()

api_id = int(os.getenv("API_ID"))
api_hash = os.getenv("API_HASH")
bot_token = os.getenv("BOT_TOKEN")
from_channel = os.getenv("FROM_CHANNEL")  # e.g. UKVFSBot
to_channel = os.getenv("TO_CHANNEL")      # e.g. @visayeitaliadarlandan

include_phrases = [
    "🇮🇹 ITALY",
    "🟢 London: Tourist/ Business/ EU Family"
]

client = TelegramClient("bot", api_id, api_hash).start(bot_token=bot_token)

@client.on(events.NewMessage(chats=from_channel))
async def handler(event):
    message_text = event.raw_text
    if all(phrase in message_text for phrase in include_phrases):
        await client.send_message(to_channel, message_text)

print("Bot is running...")
client.run_until_disconnected()
