
import discord
from discord.ext import commands
import os

TOKEN = os.getenv("DISCORD_TOKEN")

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"Bot conectado como {bot.user}!")

@bot.command()
async def ola(ctx):
    await ctx.send(f"Olá, {ctx.author.mention}! 👋")

@bot.command()
async def ping(ctx):
    await ctx.send(f"Pong! 🏓 {round(bot.latency * 1000)}ms")

bot.run(MTU4NzY5NTQyODgzNTczNzY1NA.Gj4q73.7VJUt9qfi-Mbgmq_9kuwuMFH2us196lxQV7RP8)
