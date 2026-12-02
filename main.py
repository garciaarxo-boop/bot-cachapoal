import os
import discord
from discord.ext import commands
from discord.ui import View, Button

TOKEN = os.getenv("DISCORD_TOKEN")
intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix="!", intents=intents)

# TUS PARTES EN ORDEN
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
    inter = intermedios(datos['origen'], datos['destino'])
    inter_txt = " - ".join(inter) if inter else "Directo / Sin intermedios"
    e = discord.Embed(title=f"🚌 RUTA {datos['origen']} -> {datos['destino']}", color=colores.get(estado, 0xFFAA00))
    e.add_field(name="Origen", value=datos['origen'], inline=True)
    e.add_field(name="Destino", value=datos['destino'], inline=True)
    e.add_field(name="Intermedios", value=inter_txt, inline=False)
    e.add_field(name="Salón", value=datos['salon'], inline=True)
    e.add_field(name="Chofer", value=datos['chofer'], inline=True)
    e.add_field(name="N° Máquina", value=datos['maquina'], inline=True)
    e.add_field(name="Hora salida", value=datos['salida'], inline=True)
    e.add_field(name="Hora llegada", value=datos['llegada'], inline=True)
    e.add_field(name="Estado", value=f"**{estado}**", inline=False)
    return e

class VistaRuta(View):
    def __init__(self, datos):
        super().__init__(timeout=None)
        self.datos = datos
    @discord.ui.button(label="✅ Confirmar ruta", style=discord.ButtonStyle.green)
    async def confirmar(self, interaction: discord.Interaction, button: Button):
        await interaction.response.edit_message(embed=hacer_embed(self.datos, "En curso"), view=VistaEnCurso(self.datos))
        await interaction.followup.send("✅ Ruta confirmada, ¡buen viaje!", ephemeral=True)
    @discord.ui.button(label="❌ Cancelar ruta", style=discord.ButtonStyle.red)
    async def cancelar(self, interaction: discord.Interaction, button: Button):
        await interaction.response.edit_message(embed=hacer_embed(self.datos, "Cancelada"), view=None)
    @discord.ui.button(label="🔄 Reprogramar ruta", style=discord.ButtonStyle.blurple)
    async def reprogramar(self, interaction: discord.Interaction, button: Button):
