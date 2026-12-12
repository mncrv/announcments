from dataclasses import dataclass
from datetime import datetime

import discord

from ..constants import get_local_image_path
from .database import add_event
from .image import dowload_image_bytes

# Плейсхолдер для ссылки на ивент: id события известен только после его создания
EVENT_URL_PLACEHOLDER = "{event_url}"


@dataclass
class EventDraft:
    name: str
    description: str
    start_time: datetime
    start_timestamp: int
    channel_id: int
    entity_type: discord.EntityType
    image_url: str
    announcement_main: str
    announcement_secondary: str
    event_type: int = 1

    def announcement_texts(self, event_url: str) -> tuple[str, str]:
        return (
            self.announcement_main,
            self.announcement_secondary.replace(EVENT_URL_PLACEHOLDER, event_url),
        )

    async def load_image(self) -> bytes:
        local_image_path = get_local_image_path(self.image_url)
        if local_image_path is not None:
            return local_image_path.read_bytes()

        return await dowload_image_bytes(image_url=self.image_url)

    async def create(self, guild: discord.Guild) -> discord.ScheduledEvent:
        event = await guild.create_scheduled_event(
            name=self.name,
            start_time=self.start_time,
            channel=guild.get_channel(self.channel_id),
            description=self.description,
            image=await self.load_image(),
            privacy_level=discord.PrivacyLevel.guild_only,
            entity_type=self.entity_type,
        )
        add_event(
            event_id=event.id,
            guild_id=guild.id,
            start_time=self.start_timestamp,
        )

        return event
