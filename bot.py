
from telethon import TelegramClient, events

API_ID = 30861384
API_HASH = '566c2f8479eeef8a6f6b38f5449e9c1f'
BOT_USERNAME = 'CypherFreqbot'

TARGET_GROUPS = [
    '0xsociety',
    'United NIGGAS',
    'FNF',
    'BinaryFNF'
]

client = TelegramClient('cypherpulse', API_ID, API_HASH)

@client.on(events.NewMessage(chats=BOT_USERNAME))
async def handler(event):
    message = event.message.message
    print(f"CA received: {message}")
    for group in TARGET_GROUPS:
        try:
            await client.send_message(group, message)
            print(f"Sent to {group}")
        except Exception as e:
            print(f"Failed to send to {group}: {e}")

async def main():
    await client.start()
    print("CypherFreqbot is running...")
    await client.run_until_disconnected()

import asyncio
asyncio.run(main())
