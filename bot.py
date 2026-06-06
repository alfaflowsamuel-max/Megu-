import discord
from ia import generar_respuesta
from memoria import agregar_mensaje

TOKEN = "MTUxMjU2NDUzMDk4OTc2MDU3Mg.G3hBXd.M8wia_WX-Nk9lLW96Cu6JOLrgveqlQiacL7cKQ"
intents = discord.Intents.default()
intents.message_content = True

client =  discord.Client(intents=intents)

@client.event
async def on_ready():
    print(f"conectado como {client.user}")

@client.event
async def on_message(message):
    if message.author == client.user:
        return

    if client.user in message.mentions:
        usuario_id = str(message.author.id)
        mensaje_usuario = message.content.replace(f"<@!{client.user.id}>", "").strip()
        
        # Agregar mensaje del usuario al historial
        historial = agregar_mensaje(usuario_id, "user", mensaje_usuario)
        
        # Generar respuesta utilizando la IA
        respuesta = generar_respuesta(historial, mensaje_usuario)
        
        # Agregar respuesta de la IA al historial
        agregar_mensaje(usuario_id, "assistant", respuesta)
        
        await message.channel.send(respuesta)

        await message.channel.send("¡Explosión!, ¡Megumin ataca con su magia de explosión!")

        client.run(TOKEN)