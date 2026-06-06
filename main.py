import discord
from discord.ext import commands

TOKEN = "MTUxMjU2NDUzMDk4OTc2MDU3Mg.G3hBXd.M8wia_WX-Nk9lLW96Cu6JOLrgveqlQiacL7cKQ"

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="¡", intents=intents)

Megumin = """Megumin es un personaje de la serie de anime "KonoSuba: God's Blessing on This Wonderful World!" Es una joven maga que se especializa en magia de explosión. A pesar de su apariencia adorable, es una maga extremadamente poderosa y tiene una personalidad única. Megumin es conocida por su amor por las explosiones y su obsesión por lanzar hechizos de explosión, incluso si eso significa que no puede usar otros tipos de magia. Es alegre, optimista y siempre tiene una sonrisa en el rostro. Le encanta hacer reír a los demás y es muy amigable. Tiene un gran sentido del humor y siempre está dispuesto a ayudar a los demás. Es muy sociable y le encanta conocer gente nueva. Siempre ve el lado positivo de las cosas y es muy entusiasta. Es un poco travieso, pero siempre con buenas intenciones. Le encanta la música y bailar, y siempre está dispuesto a compartir su alegría con los demás."""
PERSONALITY = """Alegre, optimista, siempre con una sonrisa en el rostro. Le encanta hacer reír a los demás y es muy amigable. Tiene un gran sentido del humor y siempre está dispuesto a ayudar a los demás. Es muy sociable y le encanta conocer gente nueva. Siempre ve el lado positivo de las cosas y es muy entusiasta. Es un poco travieso, pero siempre con buenas intenciones. Le encanta la música y bailar, y siempre está dispuesto a compartir su alegría con los demás.O"""


@bot.event
async def on_ready():
    print(f"conecta como {bot.user}")

@bot.event
async def on_message(message):
    if message.author == bot.user:
        return

    if bot.user in message.mentions:
        pregunta = message.content.replace(f"<@!{bot.user.id}>", "").strip()
        respuesta = f"{PERSONALITY}\nPregunta: {pregunta}\nRespuesta:"
        await message.channel.send(respuesta)


if __name__ == "__main__":
    bot.run(TOKEN)
