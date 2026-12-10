
import os
import asyncio
import logging
import discord
import voice_recv_dave

from discord import app_commands
from discord.ext import voice_recv
from dotenv import load_dotenv

from logConfig import setup_logging
from voice.audioReceiver import MarinAudioSink


# LOGGING
setup_logging()
logger = logging.getLogger("Marin")


# ENVIRONMENT
load_dotenv()

TOKEN = os.getenv("DISCORD_TOKEN")
GUILD_ID = os.getenv("GUILD_ID")

if not TOKEN:
    raise ValueError("DISCORD_TOKEN belum diisi di .env")

if not GUILD_ID:
    raise ValueError("GUILD_ID belum diisi di .env")


# DAVE PATCH
voice_recv_dave.install()


# BOT CLIENT
class MarinBot(discord.Client):

    def __init__(self):
        intents = discord.Intents.default()
        intents.voice_states = True

        super().__init__(intents=intents)

        self.tree = app_commands.CommandTree(self)

    async def setup_hook(self):
        guild = discord.Object(id=int(GUILD_ID))

        self.tree.copy_global_to(guild=guild)
        await self.tree.sync(guild=guild)

        logger.info("Slash commands berhasil disinkronkan.")


bot = MarinBot()


# EVENTS
@bot.event
async def on_ready():
    logger.info("Marin online sebagai %s", bot.user)


# JOIN COMMAND
@bot.tree.command(
    name="join",
    description="Marin masuk ke voice channel"
)
async def join(interaction: discord.Interaction):

    if not interaction.user.voice:
        await interaction.response.send_message(
            "Kamu harus masuk voice channel dulu!",
            ephemeral=True
        )
        return

    channel = interaction.user.voice.channel
    voice_client = interaction.guild.voice_client

    if voice_client:
        await voice_client.move_to(channel)
    else:
        voice_client = await channel.connect(
            cls=voice_recv.VoiceRecvClient
        )

    if not voice_client.is_listening():
        audio_sink = MarinAudioSink(
            asyncio.get_running_loop(),
            voice_client,
            interaction.channel
        )

        await voice_recv_dave.listen(
            voice_client,
            audio_sink
        )

    await interaction.response.send_message(
        f"Marin sudah masuk ke **{channel.name}** dan siap mendengarkan!"
    )

    logger.info("Bergabung ke voice channel: %s", channel.name)


# LEAVE COMMAND
@bot.tree.command(
    name="leave",
    description="Marin keluar dari voice channel"
)
async def leave(interaction: discord.Interaction):

    voice_client = interaction.guild.voice_client

    if voice_client is None:
        await interaction.response.send_message(
            "Marin belum berada di voice channel.",
            ephemeral=True
        )
        return

    channel_name = voice_client.channel.name

    if voice_client.is_listening():
        voice_client.stop_listening()

    await voice_client.disconnect()

    await interaction.response.send_message(
        "Marin sudah keluar dari voice channel!"
    )

    logger.info("Keluar dari voice channel: %s", channel_name)


# DEAFEN COMMAND
@bot.tree.command(
    name="deafen",
    description="Membuat Marin berhenti mendengarkan"
)
async def deafen(interaction: discord.Interaction):

    voice_client = interaction.guild.voice_client

    if voice_client is None:
        await interaction.response.send_message(
            "Marin belum berada di voice channel.",
            ephemeral=True
        )
        return

    if voice_client.is_listening():
        voice_client.stop_listening()

    await voice_client.guild.change_voice_state(
        channel=voice_client.channel,
        self_deaf=True
    )

    await interaction.response.send_message(
        "Marin sekarang deafened dan tidak mendengarkan."
    )

    logger.info("Marin berhenti mendengarkan (deafened).")


# UNDEAFEN COMMAND
@bot.tree.command(
    name="undeafen",
    description="Membuat Marin kembali mendengarkan"
)
async def undeafen(interaction: discord.Interaction):

    voice_client = interaction.guild.voice_client

    if voice_client is None:
        await interaction.response.send_message(
            "Marin belum berada di voice channel.",
            ephemeral=True
        )
        return

    await voice_client.guild.change_voice_state(
        channel=voice_client.channel,
        self_deaf=False
    )

    await asyncio.sleep(1)

    if not voice_client.is_listening():
        audio_sink = MarinAudioSink(
            asyncio.get_running_loop(),
            voice_client,
            interaction.channel
        )

        await voice_recv_dave.listen(
            voice_client,
            audio_sink
        )

    await interaction.response.send_message(
        "Marin sudah kembali mendengarkan!"
    )

    logger.info("Marin kembali mendengarkan.")


# AUDIO STATUS COMMAND
@bot.tree.command(
    name="audio_status",
    description="Memeriksa status penerimaan audio Marin"
)
async def audio_status(interaction: discord.Interaction):

    stats = voice_recv_dave.summary()

    await interaction.response.send_message(
        f"Statistik penerimaan audio:\n```python\n{stats}\n```",
        ephemeral=True
    )

    logger.info("Status audio diperiksa.")


# RUN BOT
bot.run(TOKEN)
