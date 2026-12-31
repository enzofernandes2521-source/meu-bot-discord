
import discord
from discord.ext import commands
import os

TOKEN = os.getenv("MTU4NzY5NTQyODgzNTczNzY1NA.GbvYqe.XsVk3MdQpWWvG9Ne_aXOj970UxdOI-J_VQV0LE")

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

bot.run(TOKEN)

