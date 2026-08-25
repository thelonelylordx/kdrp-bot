import discord
from discord.ext import commands

# Set up intents
intents = discord.Intents.default()
intents.message_content = True  # Allows the bot to read messages

# Initialize the bot with a command prefix
bot = commands.Bot(command_prefix="!", intents=intents)

# Event: Runs when the bot connects
@bot.event
async def on_ready():
    print(f"Logged in as {bot.user} (ID: {bot.user.id})")
    print("------")

# Simple command: Type !hello in chat and the bot will reply
@bot.command()
async def hello(ctx):
    await ctx.send(f"Hello, {ctx.author.name}!")

# Run the bot using your unique token
bot.run("MTU0MTg0NjUwNTEzMTA4MTc2OA.GUq5gM.7pzTKGsXcHdMJljeDHvg8r-rCdxGgjvfsyMHKY")