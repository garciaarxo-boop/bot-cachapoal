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
    e.add_field(name="Salon", value=datos["salon"], inline=True)
    e.add_field(name="Chofer", value=datos["chofer"], inline=True)
    e.add_field(name="N Maquina", value=datos["maquina"], inline=True)
    e.add_field(name="Hora salida", value=datos["salida"], inline=True)
    e.add_field(name="Hora llegada", value=datos["llegada"], inline=True)
    e.add_field(name="Estado", value=estado, inline=False)
    return e

from discord.ui import View, Button

class VistaRuta(View):
    def __init__(self, datos):
        super().__init__(timeout=None)
        self.datos = datos
    @discord.ui.button(label="Confirmar ruta", style=discord.ButtonStyle.green)
    async def confirmar(self, interaction: discord.Interaction, button: Button):
        await interaction.response.edit_message(embed=hacer_embed(self.datos, "En curso"), view=VistaEnCurso(self.datos))
    @discord.ui.button(label="Cancelar ruta", style=discord.ButtonStyle.red)
    async def cancelar(self, interaction: discord.Interaction, button: Button):
        await interaction.response.edit_message(embed=hacer_embed(self.datos, "Cancelada"), view=None)
    @discord.ui.button(label="Reprogramar ruta", style=discord.ButtonStyle.blurple)
    async def reprogramar(self, interaction: discord.Interaction, button: Button):
        await interaction.response.send_message("Escribe de nuevo: /ruta", ephemeral=True)

class VistaEnCurso(View):
    def __init__(self, datos):
        super().__init__(timeout=None)
        self.datos = datos
    @discord.ui.button(label="Finalizar ruta", style=discord.ButtonStyle.green)
    async def finalizar(self, interaction: discord.Interaction, button: Button):
        await interaction.response.edit_message(embed=hacer_embed(self.datos, "Finalizada"), view=None)
    @discord.ui.button(label="Cancelar ruta", style=discord.ButtonStyle.red)
    async def cancelar2(self, interaction: discord.Interaction, button: Button):
        await interaction.response.edit_message(embed=hacer_embed(self.datos, "Cancelada"), view=None)

@bot.tree.command(name="ruta", description="Crear una ruta nueva")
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
@app_commands.command(name="ruta", description="Crear una ruta nueva")
async def ruta(interaction: discord.Interaction, maquina: str, origen: str, intermedio: str, destino: str, salon: str, chofer: str, salida: str, llegada: str):
    # acá va tu código del embed que ya tienes
    # solo asegúrate que muestre:
    # Máquina: {maquina}
    # Origen: {origen}
    # Intermedio: {intermedio}
    # Destino: {destino}
    # Salón: {salon}
    # Chofer: {chofer}
    # Salida: {salida}
    # Llegada: {llegada}
    pass
    if interaction.channel_id != CANAL_SALIDAS:
        await interaction.response.send_message("Solo se usa en #salidas", ephemeral=True)
        return
    datos = {"maquina": maquina, "origen": origen, "destino": destino, "salon": salon.value, "chofer": chofer, "salida": salida, "llegada": llegada}
    await interaction.response.send_message(embed=hacer_embed(datos, "Por confirmar"), view=VistaRuta(datos))

@bot.event
async def on_ready():
    print(f"Conectado como {bot.user}")
    try:
        guild = discord.Object(id=1560755052132433990)
        bot.tree.copy_global_to(guild=guild)
        await bot.tree.sync(guild=guild)
        print("Comandos sincronizados en Nar bus")
    except Exception as e:
        print(f"Error sync: {e}")

bot.run(TOKEN)

