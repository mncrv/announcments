from discord import ui, Interaction, ButtonStyle, MediaGalleryItem, SeparatorSpacing

from dotenv import dotenv_values

from .. import utils, views
from ..constants import DEFAULT_EVENT_IMAGE_URI, get_local_image_file

config = dotenv_values("./bot/.env")

class PrewiewActionRow(ui.ActionRow):
    def __init__(self, image_url: str, main_text: str, secondary_text: str, event_id: int, event_type: int = 1, do_return: bool = True, start_time: int = None):
        super().__init__()
        self.image_url = image_url
        self.text1 = main_text,
        self.text2 = secondary_text
        self.event_id = event_id
        self.event_type = event_type
        self.do_return = do_return
        self.start_time = start_time

    @ui.button(
        label="Отмена",
        style=ButtonStyle.grey,
    )
    async def return_to_start(self, interaction: Interaction, button: ui.Button):
        event = interaction.guild.get_scheduled_event(self.event_id)
        await event.delete()
        utils.remove_event(self.event_id)
        if self.do_return:
            await interaction.response.edit_message(
                view=views.FirstStep(),
                attachments=[]
            )
        else:
            await interaction.response.edit_message(
                view=views.FinishedView(text="Событие было удалено"),
                attachments=[]
            )

    @ui.button(
        label="Отправить",
        style=ButtonStyle.success
    )
    async def send_announcment(self, interaction: Interaction, button: ui.Button):
        event_info_channel = interaction.guild.get_channel(int(config["EVENT_INFO_ID"]))
        cinema_info_channel = interaction.guild.get_channel(int(config["CINEMA_INFO_ID"]))
        announcement = views.AnnouncmentView(image_url=self.image_url, main_text=self.text1, secondary_text=self.text2)
        local_image_file = get_local_image_file(self.image_url)
        send_kwargs = {"file": local_image_file} if local_image_file else {}
        if self.event_type == 1:
            await event_info_channel.send(view=announcement, **send_kwargs)
        else:
            await cinema_info_channel.send(view=announcement, **send_kwargs)
        event = interaction.guild.get_scheduled_event(self.event_id)
        start_time = self.start_time
        if start_time is None and event is not None:
            start_time = int(event.start_time.timestamp())
        if start_time is not None:
            utils.add_event(
                event_id=self.event_id,
                guild_id=interaction.guild_id,
                start_time=start_time,
            )
        await interaction.response.edit_message(
            view=views.FinishedView(text="Событие анонсировано"),
            attachments=[]
        )

class AnnouncmentPreview(ui.LayoutView):
    def __init__(self, image_url: str = DEFAULT_EVENT_IMAGE_URI, main_text: str = "", secondary_text: str = "", event_id: int = None, event_type: int = 1, do_return: bool = True, start_time: int = None):
        super().__init__()
        self.text1 = main_text  
        self.text2 = secondary_text
        self.image_url = image_url
        self.event_id = event_id
        self.event_type = event_type
        self.do_return = do_return
        self.start_time = start_time
        
        self.container = ui.Container()
        self.gallery = ui.MediaGallery(MediaGalleryItem(image_url))
        self.container.add_item(self.gallery)
        self.container.add_item(ui.Separator(visible=True, spacing=SeparatorSpacing.large))
        self.container.add_item(ui.TextDisplay(self.text1))
        self.container.add_item(ui.Separator(visible=True, spacing=SeparatorSpacing.large))
        self.container.add_item(ui.TextDisplay(self.text2))
        self.container.add_item(ui.Separator(visible=True, spacing=SeparatorSpacing.large))
        self.add_item(self.container)
        self.add_item(PrewiewActionRow(image_url=self.image_url, main_text=self.text1, secondary_text=self.text2, event_id = self.event_id, event_type=self.event_type, do_return=self.do_return, start_time=self.start_time))