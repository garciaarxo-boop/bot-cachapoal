import os
import discord
from discord.ext import commands
from discord import app_commands

TOKEN = os.getenv("DISCORD_TOKEN")
intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix="!", intents=intents)

CANAL_SALIDAS = 1577527356359180332

RUTA_PICHI = ["Santiago", "Rancagua", "San Fernando", "Pichilemu"]
RUTA_SUR = ["Santiago", "Rancagua", "San Fernando", "Curico", "Talca", "Linares", "San Carlos", "Chillan"]
RUTAS = [RUTA_PICHI, RUTA_SUR]

def intermedios(origen, destino):
    for ruta in RUTAS:
        if origen in ruta and destino in ruta:
            i1 = ruta.index(origen)
            i2 = ruta.index(destino)
            if i1 < i2:
                return ruta[i1+1:i2]
            else:
                return list(reversed(ruta[i2+1:i1]))
    return []

def hacer_embed(datos, estado):
    colores = {"Por confirmar": 0xFFAA00, "En curso": 0x00CC66, "Finalizada": 0x808080, "Cancelada": 0xFF0000}
    inter = intermedios(datos["origen"], datos["destino"])
    inter_txt = " - ".join(inter) if inter else "Directo"
    titulo = "RUTA " + datos["origen"] + " -> " + datos["destino"]
    e = discord.Embed(title=titulo, color=colores.get(estado, 0xFFAA00))
    e.add_field(name="Origen", value=datos["origen"], inline=True)
    e.add_field(name="Destino", value=datos["destino"], inline=True)
    e.add_field(name="Intermedios", value=inter_txt, inline=False)
    e.add_field(name="Sal

