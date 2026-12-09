import time
from datetime import time as dt_time, timezone

from discord.ext import commands, tasks
from discord import app_commands, Interaction

from .views import FirstStep
from . import utils

from dotenv import dotenv_values

config = dotenv_values("./bot/.env")

# Время отправки напоминаний по МСК (UTC+3) — только днём, 3 раза в день
ANNOUNCEMENT_TIMES_MSK = (10, 14, 18)
MSK_UTC_OFFSET_HOURS = 3
ANNOUNCEMENT_TIMES_UTC = [
    dt_time(hour=(hour - MSK_UTC_OFFSET_HOURS) % 24, tzinfo=timezone.utc)
    for hour in ANNOUNCEMENT_TIMES_MSK
]
# Ссылки на ивенты, которые начнутся в ближайшие N часов
UPCOMING_EVENTS_WINDOW_HOURS = 24


class Main(commands.Cog):
    def __init__(self, bot: commands.Bot):
        self.bot = bot
        utils.init_db()
        self.announce_upcoming_events.start()

    def cog_unload(self):
        self.announce_upcoming_events.cancel()

    @app_commands.command(
        name="send_announcment",
        description="Анонсируйте событие",
    )
    async def send_announcment(self, interaction: Interaction):
        view = FirstStep()
        user_roles = [role.id for role in interaction.user.roles]
        accepted_roles = [int(id) for id in config["ACCEPTED_ROLES_IDS"].split(",")]
        has_permissions = False
        for role in user_roles:
            if role in accepted_roles:
                has_permissions = True
                break
        if has_permissions:
            await interaction.response.send_message(view=view, ephemeral=True)
        else:
            await interaction.response.send_message(content="У вас недостаточно прав для использования данной комманды.")

    @tasks.loop(time=ANNOUNCEMENT_TIMES_UTC)
    async def announce_upcoming_events(self):
        now_ts = int(time.time())
        utils.remove_passed_events(now_ts=now_ts)

        general_chat_id = config.get("GENERAL_CHAT_ID")
        guild = self.bot.get_guild(int(config["GUILD_ID"]))
        if not general_chat_id or guild is None:
            return

        channel = guild.get_channel(int(general_chat_id))
        if channel is None:
            return

        events = utils.get_upcoming_events(
            guild_id=guild.id,
            now_ts=now_ts,
            within_seconds=UPCOMING_EVENTS_WINDOW_HOURS * 60 * 60,
        )
        # Если в ближайшем окне ивентов нет — напоминаем о самом ближайшем
        if not events:
            events = utils.get_upcoming_events(
                guild_id=guild.id,
                now_ts=now_ts,
                limit=1,
            )
        if not events:
            return

        links = "\n".join(
            f"https://discord.com/events/{guild.id}/{event['event_id']}"
            for event in events
        )
        await channel.send(content=links)

    @announce_upcoming_events.before_loop
    async def before_announce_upcoming_events(self):
        await self.bot.wait_until_ready()
