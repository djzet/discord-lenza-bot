import discord
import requests
import os

DISCORD_TOKEN = os.getenv('DISCORD_TOKEN')
LENZA_WEBHOOK = os.getenv('LENZA_WEBHOOK_URL')

intents = discord.Intents.default()
intents.voice_states = True
intents.members = True

client = discord.Client(intents=intents)

@client.event
async def on_ready():
    print(f'{client.user} готов!')

@client.event
async def on_voice_state_update(member, before, after):
    if member.bot: return
    
    guild = member.guild
    
    if before.channel is None and after.channel:
        msg = f"🔊 {member.display_name} зашёл в {after.channel.name} ({guild.name})"
        requests.post(LENZA_WEBHOOK, json={'content': msg})
    elif before.channel and after.channel is None:
        msg = f"🔇 {member.display_name} вышел из {before.channel.name} ({guild.name})"
        requests.post(LENZA_WEBHOOK, json={'content': msg})

client.run(DISCORD_TOKEN)
