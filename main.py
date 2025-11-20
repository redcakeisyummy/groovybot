# import
import discord
import os
from dotenv import load_dotenv

load_dotenv()
bot = discord.Bot()

#bot event
@bot.event
async def on_ready():
    print(f"{bot.user} is now ready!")

#run
bot.run(os.getenv('TOKEN'))
