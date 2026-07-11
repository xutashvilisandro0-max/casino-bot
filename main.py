import discord
from discord.ext import commands
TOKEN=MTUyNTlzOTEwNTlwNDUxODk4Mw.GEJkT-d.dhlKGllRyah61KkROmWtev5h_BTHyooAw-joho
intents=discord.intents.default()
intents.mesage_content=True
intents.members=true
bot=command.bot(command_prefix="!",intents=intents
@bot.event
async def on_ready():
print(f"{bot.user} is online!")
bot.run (TOKEN)
