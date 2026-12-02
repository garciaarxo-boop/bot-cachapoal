import discord
from discord import app_commands
from discord.ext import commands
import os
import json
from datetime import datetime

TOKEN = os.getenv("DISCORD_TOKEN")
GUILD_ID = int(os.getenv("GUILD_ID", "0"))
CANAL_SALIDAS = int(os.getenv("CANAL_SALIDAS", "0"))
CANAL_REGISTRO = int(os.getenv("CANAL_REGISTRO", "0"))

CIUDADES = [
    "Santiago",
    "Rancagua",
    "San Fernando",
    "Pichilemu",
    "Curicó",
    "Talca",
    "Linares",
    "San Carlos",
    "Chillán",
]

RUTA_PICHI = ["Santiago", "Rancagua", "San Fernando", "Pichilemu"]
RUTA_SUR = ["Santiago", "Rancagua", "San Fernando", "Curicó", "Talca", "Linares", "San Carlos", "Chillán"]

def intermedios(origen, destino):
    if origen == "Pichilemu" or destino == "Pichilemu":
        ruta = RUTA_PICHI
    else:
        ruta = RUTA_SUR
    try:
        i1 = ruta.index(origen)
        i2 = ruta.index(destino)
    except ValueError:
        return []
    if i1 < i2:
        return ruta[i1+1:i2]
    else:
        return list(reversed(ruta[i2+1:i1]))

def hacer_embed(datos):
    embed = discord.Embed(title="🚌 Nueva Salida", color=0x00FF00, timestamp=datetime.now())
    embed.add_field(name="Máquina", value=datos["maquina"], inline=True)
    embed.add_field(name="Origen", value=datos["origen"], inline=True)
    embed.add_field(name="Intermedio", value=datos.get("intermedio", "Sin intermedio"), inline=True)
    embed.add_field(name="Destino", value=datos["destino"], inline=True)
    embed.add_field(name="Salón", value=datos["salon"], inline=True)
    embed.add_field(name="Chofer", value=datos["chofer"], inline=True)
    embed.add_field(name="Salida", value=datos["salida"], inline=True)
    embed.add_field(name="Llegada", value=datos["llegada"], inline=True)
    return embed

intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"Conectado como {bot.user}")
    try:
        guild = discord.Object(id=GUILD_ID)
        bot.tree.copy_global_to(guild=guild)
        await bot.tree.sync(guild=guild)
        print("Comandos sincronizados")
    except Exception as e:
        print(f"Error sync: {e}")@bot.tree.command(name="ruta", description="Crear una ruta nueva")
@app_commands.describe(maquina="N Maquina Ej: E-02", origen="Ej: Santiago", intermedio="Ej: Rancagua", destino="Ej: Pichilemu", salon="Elige el salon", chofer="Ej: Juan", salida="Ej: 18:30", llegada="Ej: 22:00")
@app_commands.choices(
    origen=[app_commands.Choice(name=c, value=c) for c in CIUDADES],
    intermedio=[app_commands.Choice(name="Sin intermedio", value="Sin intermedio")] + [app_commands.Choice(name=c, value=c) for c in CIUDADES],
    destino=[app_commands.Choice(name=c, value=c) for c in CIUDADES],
    salon=[
        app_commands.Choice(name="Salon Cama", value="Salon Cama"),
        app_commands.Choice(name="Salon Semi", value="Salon Semi"),
        app_commands.Choice(name="Premium", value="Premium"),
    ],
)
async def ruta_slash(interaction: discord.Interaction, maquina: str, origen: str, intermedio: str, destino: str, salon: str, chofer: str, salida: str, llegada: str):
    if interaction.channel_id != CANAL_SALIDAS:
        await interaction.response.send_message("Solo se usa en #salidas", ephemeral=True)
        return
    datos = {"maquina": maquina, "origen": origen, "intermedio": intermedio, "destino": destino, "salon": salon, "chofer": chofer, "salida": salida, "llegada": llegada}
    embed = hacer_embed(datos)
    await interaction.response.send_message(embed=embed)
    try:
        with open("rutas.json", "a", encoding="utf-8") as f:
            f.write(json.dumps(datos, ensure_ascii=False) + "\n")
    except Exception as e:
        print(e)

@bot.tree.command(name="registro", description="Ver registro de rutas")
async def registro(interaction: discord.Interaction):
    await interaction.response.send_message("Revisa el archivo rutas.json o el canal de registro", ephemeral=True)

bot.run(TOKEN)


