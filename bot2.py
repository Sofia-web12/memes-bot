import discord
from discord.ext import commands
import random
import os
from psw import gen_pass

intents = discord.Intents.default() #Permiso
intents.message_content = True

bot = commands.Bot(command_prefix='$', intents=intents)

@bot.event
async def on_ready():
    print(f'Hemos iniciado sesión como {bot.user}')

@bot.command()
async def hello(ctx):
    await ctx.send(f'Hola, soy un bot {bot.user}!')

@bot.command()
async def heh(ctx, count_heh = 5):
    await ctx.send("he" * count_heh)

@bot.command()
async def hi(ctx):
    await ctx.send("Hola amigo soy Sofia")

@bot.command()
async def repeat(ctx, times: int, content='repeating...'):
    """Repeat a menssage multiple times."""
    for i in range(times):
        await ctx.send(content)

# 🎲 SUERTE
@bot.command()
async def suerte(ctx):
    frases = [
        "Hoy tendrás mucha suerte 🍀",
        "Mejor quédate en casa 😅",
        "Algo inesperado te sorprenderá 👀",
        "Hoy no es tu día... pero mañana sí 😎"
    ]
    await ctx.send(random.choice(frases))

# 🤯 VERDAD O RETO
@bot.command()
async def vor(ctx):
    opciones = ["verdad", "reto"]
    await ctx.send(f"{ctx.author.mention} te toca: {random.choice(opciones)} 😏")

# 🧠 ADIVINA EL NÚMERO
@bot.command()
async def adivina(ctx, numero: int):
    secreto = random.randint(1, 10)
    if numero == secreto:
        await ctx.send("🎉 ¡Le acertaste!")
    else:
        await ctx.send(f"❌ Era {secreto}, casi...")

@bot.command()
async def psw(ctx):
    password = gen_pass(8)
    await ctx.send(f"Tu contraseña segura es: {password}")    

@bot.command()
async def meme(ctx):
    img_name = random.choice(os.listdir('imagenes'))
    with open(f'imagenes/{img_name}', 'rb') as f:
        picture = discord.File(f)
 
    await ctx.send(file=picture)

#memes categorias
memes = {
    "animales": [
        'imagenes/animales1.jpeg',
        'imagenes/animales2.jpg'
    ],
    "gaming": [
        'imagenes/gamings1.png',
        'imagenes/gamings2.jpeg'
    ],
    "escuela": [
        'imagenes/escuela1.png',
        'imagenes/escuela2.webp'
    ]
}

@bot.command()
async def mem(ctx, categoria):
    categoria = categoria.lower()

    if categoria in memes:
        archivo = random.choice(memes[categoria])
        with open(archivo, 'rb') as f:
            picture = discord.File(f)
        await ctx.send(file=picture)

bot.run("")