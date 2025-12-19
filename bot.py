import discord
import os
from modelo import get_class
import random
from discord.ext import commands

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='$', intents=intents)

@bot.event
async def on_ready():
    print(f'We have logged in as {bot.user}')

@bot.command()
async def hello(ctx):
    await ctx.send(f'Hola, soy un bot {bot.user}!')

@bot.command()
async def heh(ctx, count_heh = 5):
    await ctx.send("he" * count_heh)

@bot.command()
async def anime_img(ctx):
    imagenes = os.listdir("anime")
    with open(f'anime/{random.choice(imagenes)}', 'rb') as f:
            picture = discord.File(f)
    await ctx.send(file=picture)

@bot.command()
async def saludo(ctx):
    await ctx.send("hola Nathalia bienvenida a discord")

@bot.command()
async def suma(ctx, numero1:int , numero2:int):
    await ctx.send(f"la suma es : {numero1 + numero2}")

@bot.command()
async def imagen(ctx):
    if ctx.message.attachments:
        for attachment in ctx.message.attachments:
            file_name = attachment.filename
            file_url = attachment.url
            await attachment.save(f"./{file_name}")
            await ctx.send(get_class(model_path="keras_model.h5", labels_path="labels.txt", image_path=f"./{file_name}"))
    else:
        await ctx.send("no me enviastevun archivo, envialo!")

bot.run("")