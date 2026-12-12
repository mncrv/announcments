from discord import ui, Interaction, ButtonStyle, MediaGalleryItem, SeparatorSpacing

from dotenv import dotenv_values

from .. import utils, views
from ..constants import get_local_image_file

config = dotenv_values("./bot/.env")

class PrewiewActionRow(ui.ActionRow):
    def __init__(self, draft: utils.EventDraft, do_return: bool = True):
        super().__init__()
        self.draft = draft
        self.do_return = do_return

    @ui.button(
        label="Отмена",
        style=ButtonStyle.grey,
    )
    async def return_to_start(self, interaction: Interaction, button: ui.Button):
        # Событие ещё не создано, поэтому удалять нечего
        if self.do_return:
            await interaction.response.edit_message(
                view=views.FirstStep(),
                attachments=[]
            )
        else:
            await interaction.response.edit_message(
                view=views.FinishedView(text="Событие не было создано"),
                attachments=[]
            )

    @ui.button(
        label="Отправить",
        style=ButtonStyle.success
    )
    async def send_announcment(self, interaction: Interaction, button: ui.Button):
        # Событие создаётся только после одобрения стаффом
        await interaction.response.defer()

        event = await self.draft.create(interaction.guild)
        main_text, secondary_text = self.draft.announcement_texts(
            f"https://discord.gg/heavenlyy?event={event.id}"
        )
        event_info_channel = interaction.guild.get_channel(int(config["EVENT_INFO_ID"]))
        cinema_info_channel = interaction.guild.get_channel(int(config["CINEMA_INFO_ID"]))
        announcement = views.AnnouncmentView(
            image_url=self.draft.image_url,
            main_text=main_text,
            secondary_text=secondary_text,
        )
        local_image_file = get_local_image_file(self.draft.image_url)
        send_kwargs = {"file": local_image_file} if local_image_file else {}
        if self.draft.event_type == 1:
            await event_info_channel.send(view=announcement, **send_kwargs)
        else:
            await cinema_info_channel.send(view=announcement, **send_kwargs)
        await interaction.message.edit(
            view=views.FinishedView(text="Событие анонсировано"),
            attachments=[]
        )

class AnnouncmentPreview(ui.LayoutView):
    def __init__(self, draft: utils.EventDraft, do_return: bool = True, preview_event_url: str = ""):
        # Без таймаута: стафф может одобрить ивент в любое время
        super().__init__(timeout=None)
        self.draft = draft
        self.do_return = do_return
        self.image_url = draft.image_url

        main_text, secondary_text = draft.announcement_texts(preview_event_url)

        self.container = ui.Container()
        self.gallery = ui.MediaGallery(MediaGalleryItem(self.image_url))
        self.container.add_item(self.gallery)
        self.container.add_item(ui.Separator(visible=True, spacing=SeparatorSpacing.large))
        self.container.add_item(ui.TextDisplay(main_text))
        self.container.add_item(ui.Separator(visible=True, spacing=SeparatorSpacing.large))
        self.container.add_item(ui.TextDisplay(secondary_text))
        self.container.add_item(ui.Separator(visible=True, spacing=SeparatorSpacing.large))
        self.add_item(self.container)
        self.add_item(PrewiewActionRow(draft=self.draft, do_return=self.do_return))
