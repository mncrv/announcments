import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from discord import Intents
from discord.ext import commands
import traceback
from dotenv import dotenv_values

config = dotenv_values("./bot/.env")

intents = Intents().all()
bot = commands.Bot(command_prefix="$", help_command=None, intents=intents)


# Загрузка всех cogs aka роутеров

@bot.event
async def on_ready():
    for directory in os.listdir("./bot/cogs"):
        for filename in os.listdir(f"./bot/cogs/{directory}"):
            if filename == "__init__.py":
                await bot.load_extension(f"bot.cogs.{directory}.{filename[:-3]}")
    synced = await bot.tree.sync()
    print(f"Logged in as {bot.user} (ID: {bot.user.id})\nSynced {len(synced)} commands")

@bot.event
async def on_command_error(ctx: commands.Context, error):
    if not isinstance(error, commands.CommandNotFound):
        traceback.print_exception(type(error), error, error.__traceback__)

if __name__ == "__main__":
    bot.run(config["TOKEN"])